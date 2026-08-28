import json
import os
import tempfile

import cv2
import torch
from PIL import Image
from transformers import AutoModelForMultimodalLM, AutoProcessor


MODEL_NAME = "HuggingFaceTB/SmolVLM-256M-Instruct"

_processor = None
_model = None


def _load_model():
    global _processor, _model

    if _processor is not None and _model is not None:
        return

    print(f"Loading visual analysis model: {MODEL_NAME} on cpu")

    _processor = AutoProcessor.from_pretrained(
        MODEL_NAME
    )

    _model = AutoModelForMultimodalLM.from_pretrained(
        MODEL_NAME,
        dtype=torch.float32
    )

    _model.to("cpu")
    _model.eval()

    print("Visual analysis model loaded.")


def _extract_frames(
    video_path: str,
    number_of_frames: int = 5,
) -> list[Image.Image]:

    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError("Could not open video for visual analysis.")

    frame_count = int(
        video.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    if frame_count <= 0:
        video.release()
        raise ValueError(
            "Could not determine video frame count."
        )

    # Pick evenly distributed frames.
    if frame_count <= number_of_frames:
        frame_indices = list(range(frame_count))
    else:
        frame_indices = [
            int(
                i * (frame_count - 1)
                / (number_of_frames - 1)
            )
            for i in range(number_of_frames)
        ]

    frames = []

    for index in frame_indices:
        video.set(
            cv2.CAP_PROP_POS_FRAMES,
            index,
        )

        success, frame = video.read()

        if not success:
            continue

        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB,
        )

        frames.append(Image.fromarray(frame))

    video.release()

    if not frames:
        raise ValueError(
            "Could not extract any frames from video."
        )

    return frames


def _analyze_frame(
    image: Image.Image,
) -> str:

    _load_model()

    prompt = """
Analyze this frame from a person's professional introduction video.

Focus ONLY on visible visual information.

Evaluate:
1. Background/environment
2. Person's attire
3. Camera framing
4. Lighting
5. Visible presentation/professional appearance

Do not guess anything that cannot be clearly seen.

Do not identify the person.

Return a short factual description.
Do not make jokes.
Do not use slang.
"""

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "image": image,
                },
                {
                    "type": "text",
                    "text": prompt,
                },
            ],
        }
    ]

    inputs = _processor.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_dict=True,
        return_tensors="pt",
    )

    inputs = {
        key: value.to("cpu")
        if hasattr(value, "to")
        else value
        for key, value in inputs.items()
    }

    with torch.no_grad():
        generated_ids = _model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False,
        )

    input_length = inputs["input_ids"].shape[-1]

    generated_text = _processor.batch_decode(
        generated_ids[:, input_length:],
        skip_special_tokens=True,
    )[0].strip()

    return generated_text


def _build_visual_metadata(
    observations: list[str],
) -> dict:

    combined = "\n".join(observations)
    lower = combined.lower()

    metadata = {
        "background": "Not clearly observable.",
        "attire": "Not clearly observable.",
        "framing": "Not clearly observable.",
        "lighting": "Not clearly observable.",
        "visible_presentation": "Not clearly observable.",
        "overall_visual_professionalism": (
            "Not clearly observable."
        ),
    }

    # ---------------------------------------------------------
    # BACKGROUND
    # ---------------------------------------------------------

    if any(
        phrase in lower
        for phrase in [
            "plain white wall",
            "white wall",
            "plain wall",
            "plain background",
            "clean background",
            "professional background",
            "office",
            "studio",
        ]
    ):
        metadata["background"] = (
            "The background appears clean and relatively "
            "uncluttered."
        )

    elif any(
        phrase in lower
        for phrase in [
            "cluttered",
            "messy",
            "disorganized",
            "untidy",
            "crowded background",
        ]
    ):
        metadata["background"] = (
            "The background appears somewhat cluttered."
        )

    elif any(
        phrase in lower
        for phrase in [
            "bedroom",
            "living room",
            "home",
            "indoor",
        ]
    ):
        metadata["background"] = (
            "The video appears to have been recorded "
            "in an indoor personal environment."
        )

    # ---------------------------------------------------------
    # ATTIRE
    # ---------------------------------------------------------

    if any(
        phrase in lower
        for phrase in [
            "black suit",
            "formal suit",
            "business suit",
            "blazer",
            "formal attire",
            "formal clothing",
            "business attire",
            "dress shirt",
            "formal shirt",
        ]
    ):
        metadata["attire"] = (
            "The person appears to be wearing formal attire."
        )

    elif any(
        phrase in lower
        for phrase in [
            "casual shirt",
            "casual clothing",
            "casually dressed",
            "t-shirt",
            "t shirt",
        ]
    ):
        metadata["attire"] = (
            "The person appears to be wearing casual attire."
        )

    elif any(
        phrase in lower
        for phrase in [
            "dark shirt",
            "black shirt",
            "dark clothing",
        ]
    ):
        metadata["attire"] = (
            "The person appears to be wearing a dark-colored "
            "shirt or clothing."
        )

    # ---------------------------------------------------------
    # FRAMING
    # ---------------------------------------------------------

    if any(
        phrase in lower
        for phrase in [
            "close to the camera",
            "close-up",
            "close up",
            "head and shoulders",
            "upper body",
        ]
    ):
        metadata["framing"] = (
            "The person is framed relatively close to the camera."
        )

    elif any(
        phrase in lower
        for phrase in [
            "front of the image",
            "center of the frame",
            "centered",
            "front-facing",
            "front facing",
        ]
    ):
        metadata["framing"] = (
            "The person is clearly visible within the camera frame."
        )

    elif any(
        phrase in lower
        for phrase in [
            "left side of frame",
            "right side of frame",
            "side of frame",
        ]
    ):
        metadata["framing"] = (
            "The person is positioned toward one side "
            "of the camera frame."
        )

    # ---------------------------------------------------------
    # LIGHTING
    # ---------------------------------------------------------

    if any(
        phrase in lower
        for phrase in [
            "soft, even lighting",
            "soft lighting",
            "even lighting",
            "good lighting",
            "well lit",
            "well-lit",
            "adequately lit",
            "bright lighting",
        ]
    ):
        metadata["lighting"] = (
            "The subject appears adequately and evenly lit."
        )

    elif any(
        phrase in lower
        for phrase in [
            "shadows",
            "strong shadows",
            "harsh shadows",
            "dark lighting",
            "dim lighting",
            "poor lighting",
            "low light",
        ]
    ):
        metadata["lighting"] = (
            "The lighting produces noticeable shadows "
            "or uneven illumination."
        )

    # ---------------------------------------------------------
    # VISIBLE PRESENTATION
    # ---------------------------------------------------------

    presentation_positive = [
        "clear",
        "professional",
        "serious",
        "focused",
        "well presented",
        "confident",
        "neat",
    ]

    presentation_negative = [
        "unclear",
        "blurry",
        "obscured",
        "poorly presented",
        "distracting",
    ]

    positive_count = sum(
        phrase in lower
        for phrase in presentation_positive
    )

    negative_count = sum(
        phrase in lower
        for phrase in presentation_negative
    )

    if positive_count > negative_count:
        metadata["visible_presentation"] = (
            "The person is clearly visible and presents "
            "themselves in a focused and professional manner."
        )

    elif negative_count > positive_count:
        metadata["visible_presentation"] = (
            "The person's visible presentation could be improved "
            "for a professional introduction."
        )

    else:
        metadata["visible_presentation"] = (
            "The person is visibly presenting themselves "
            "in an introduction-video setting."
        )

    # ---------------------------------------------------------
    # OVERALL VISUAL PROFESSIONALISM
    # ---------------------------------------------------------

    positive_signals = [
        "professional",
        "formal",
        "clean",
        "well lit",
        "well-lit",
        "soft lighting",
        "even lighting",
        "clear",
        "focused",
        "serious",
        "neat",
    ]

    negative_signals = [
        "messy",
        "cluttered",
        "disorganized",
        "poor lighting",
        "low light",
        "dark lighting",
        "blurry",
        "distracting",
        "poorly presented",
    ]

    positive_score = sum(
        phrase in lower
        for phrase in positive_signals
    )

    negative_score = sum(
        phrase in lower
        for phrase in negative_signals
    )

    if positive_score >= negative_score + 2:
        metadata["overall_visual_professionalism"] = (
            "The visible presentation appears professional."
        )

    elif negative_score >= positive_score + 2:
        metadata["overall_visual_professionalism"] = (
            "The visible presentation could be improved "
            "for a professional setting."
        )

    else:
        metadata["overall_visual_professionalism"] = (
            "The visible presentation appears reasonably "
            "professional."
        )

    return metadata


def analyze_video_visual_metadata(
    video_path: str,
) -> dict:

    frames = _extract_frames(
        video_path,
        number_of_frames=5,
    )

    observations = []

    for index, frame in enumerate(frames):
        try:
            observation = _analyze_frame(frame)

            print(
                f"Visual frame {index + 1} response: "
                f"{observation}"
            )

            if observation:
                observations.append(observation)

        except Exception as error:
            print(
                f"Could not analyze visual frame "
                f"{index + 1}: {error}"
            )

    if not observations:
        raise RuntimeError(
            "The visual analysis model did not return "
            "any usable observations."
        )

    metadata = _build_visual_metadata(
        observations
    )

    print(
        "Final visual metadata:",
        metadata,
    )

    return metadata
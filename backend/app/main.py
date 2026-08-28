import os
import tempfile

import cv2
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import ValidationError

from app.schemas import AssessmentResponse, ProfileData
from app.services.assessment import build_assessment_data
from app.services.llm import upload_document
from app.services.transcription import transcribe_video
from app.services.video_analysis import (
    analyze_video_technical_metadata,
)
from app.services.vision_analysis import (
    analyze_video_visual_metadata,
)


app = FastAPI(
    title="How Cooked Am I?",
    version="0.1.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://how-cooked-am-le1o61lej-avinash0717s-projects.vercel.app",
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


MAX_VIDEO_DURATION = 120

ALLOWED_VIDEO_TYPES = {
    "video/mp4",
    "video/webm",
    "video/quicktime",
}


@app.get("/")
def root():
    return {
        "message": "How Cooked Am I? backend is running."
    }


@app.post(
    "/api/analyze",
    response_model=AssessmentResponse,
)
async def analyze_profile(
    targetRole: str = Form(...),
    collegeCgpa: float | None = Form(None),
    tenthPercentage: float | None = Form(None),
    twelfthPercentage: float | None = Form(None),
    resume: UploadFile | None = File(None),
    certifications: list[UploadFile] | None = File(None),
    introductionVideo: UploadFile | None = File(None),
    linkedin: UploadFile | None = File(None),
):
    # --------------------------------------------------
    # Temporary document paths
    # --------------------------------------------------

    resume_temp_path = None
    linkedin_temp_path = None
    certification_temp_paths = []

    # --------------------------------------------------
    # Resume
    # --------------------------------------------------

    resume_data = None

    if resume is not None:
        if resume.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail="Resume must be a PDF file.",
            )

        suffix = os.path.splitext(
            resume.filename or ".pdf"
        )[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:
            resume_temp_path = temp_file.name

            while chunk := await resume.read(1024 * 1024):
                temp_file.write(chunk)

        resume_data = {
            "fileName": resume.filename or "resume.pdf",
            "received": True,
        }

    # --------------------------------------------------
    # Certifications
    # --------------------------------------------------

    certification_data = []

    for certification in certifications or []:
        if certification.content_type not in {
            "application/pdf",
            "image/jpeg",
            "image/png",
            "image/webp",
        }:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Unsupported certificate format: "
                    f"{certification.filename}"
                ),
            )

        suffix = os.path.splitext(
            certification.filename or ""
        )[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:
            temp_path = temp_file.name

            while chunk := await certification.read(
                1024 * 1024
            ):
                temp_file.write(chunk)

        certification_temp_paths.append(
            {
                "path": temp_path,
                "mimeType": certification.content_type,
            }
        )

        certification_data.append(
            {
                "fileName": (
                    certification.filename
                    or "certificate"
                ),
                "fileType": certification.content_type,
                "received": True,
            }
        )

    # --------------------------------------------------
    # LinkedIn PDF
    # --------------------------------------------------

    linkedin_data = None

    if linkedin is not None:
        if linkedin.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail=(
                    "LinkedIn profile data must be "
                    "a PDF file."
                ),
            )

        suffix = os.path.splitext(
            linkedin.filename or ".pdf"
        )[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:
            linkedin_temp_path = temp_file.name

            while chunk := await linkedin.read(
                1024 * 1024
            ):
                temp_file.write(chunk)

        linkedin_data = {
            "fileName": (
                linkedin.filename
                or "linkedin-profile.pdf"
            ),
            "fileType": (
                linkedin.content_type
                or "application/pdf"
            ),
            "received": True,
        }

    # --------------------------------------------------
    # Introduction Video
    # --------------------------------------------------

    introduction_video_data = None

    if introductionVideo is not None:
        if (
            introductionVideo.content_type
            not in ALLOWED_VIDEO_TYPES
        ):
            raise HTTPException(
                status_code=400,
                detail=(
                    "Unsupported video format. "
                    "Please upload MP4, WEBM, or MOV."
                ),
            )

        suffix = os.path.splitext(
            introductionVideo.filename or ""
        )[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:
            temp_path = temp_file.name

            while chunk := await introductionVideo.read(
                1024 * 1024
            ):
                temp_file.write(chunk)

        try:
            # ------------------------------------------
            # 1. Read technical video information
            # ------------------------------------------

            video = cv2.VideoCapture(temp_path)

            if not video.isOpened():
                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Could not read the uploaded "
                        "video."
                    ),
                )

            fps = video.get(cv2.CAP_PROP_FPS)

            frame_count = video.get(
                cv2.CAP_PROP_FRAME_COUNT
            )

            if fps <= 0 or frame_count <= 0:
                video.release()

                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Could not determine video "
                        "duration."
                    ),
                )

            duration = frame_count / fps

            video.release()

            if duration > MAX_VIDEO_DURATION:
                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Introduction video must be "
                        "under 2 minutes."
                    ),
                )

            # ------------------------------------------
            # 2. Generate transcript
            # ------------------------------------------

            try:
                transcript = transcribe_video(
                    temp_path
                )
            except Exception as error:
                raise HTTPException(
                    status_code=500,
                    detail=(
                        "Could not transcribe the "
                        f"introduction video: {error}"
                    ),
                )

            # ------------------------------------------
            # 3. Technical metadata
            # ------------------------------------------

            try:
                technical_metadata = (
                    analyze_video_technical_metadata(
                        temp_path
                    )
                )
            except Exception as error:
                raise HTTPException(
                    status_code=500,
                    detail=(
                        "Could not analyze the "
                        f"technical video metadata: {error}"
                    ),
                )

            # ------------------------------------------
            # 4. Visual metadata
            # ------------------------------------------

            try:
                visual_metadata = (
                    analyze_video_visual_metadata(
                        temp_path
                    )
                )
            except Exception as error:
                raise HTTPException(
                    status_code=500,
                    detail=(
                        "Could not analyze the "
                        "visual content of the "
                        f"introduction video: {error}"
                    ),
                )

            # ------------------------------------------
            # 5. Build final video data
            # ------------------------------------------

            introduction_video_data = {
                "fileName": (
                    introductionVideo.filename
                    or "introduction-video"
                ),
                "fileType": (
                    introductionVideo.content_type
                    or "unknown"
                ),
                "durationSeconds": round(
                    duration,
                    2,
                ),
                "transcript": transcript,
                "technicalMetadata": (
                    technical_metadata
                ),
                "visualMetadata": (
                    visual_metadata
                ),
                "received": True,
            }

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    # --------------------------------------------------
    # Build Pydantic profile
    # --------------------------------------------------

    try:
        profile = ProfileData(
            targetRole=targetRole,
            collegeCgpa=collegeCgpa,
            tenthPercentage=tenthPercentage,
            twelfthPercentage=twelfthPercentage,
            resume=resume_data,
            certifications=certification_data,
            introductionVideo=introduction_video_data,
            linkedin=linkedin_data,
        )

    except ValidationError as error:
        raise HTTPException(
            status_code=422,
            detail=error.errors(),
        )

    # --------------------------------------------------
    # Upload documents to Gemini
    # --------------------------------------------------

    document_parts = []

    if resume_temp_path:
        document_parts.append(
            upload_document(
                resume_temp_path,
                "application/pdf",
            )
        )

    if linkedin_temp_path:
        document_parts.append(
            upload_document(
                linkedin_temp_path,
                "application/pdf",
            )
        )

    for certificate in certification_temp_paths:
        document_parts.append(
            upload_document(
                certificate["path"],
                certificate["mimeType"],
            )
        )

    # --------------------------------------------------
    # Generate assessment
    # --------------------------------------------------

    try:
        assessment_data = build_assessment_data(
            profile,
            document_parts=document_parts,
        )

        return {
            "success": True,
            "assessmentData": assessment_data,
        }

    finally:
        # ----------------------------------------------
        # Remove local temporary files
        # ----------------------------------------------

        if (
            resume_temp_path
            and os.path.exists(resume_temp_path)
        ):
            os.remove(resume_temp_path)

        if (
            linkedin_temp_path
            and os.path.exists(linkedin_temp_path)
        ):
            os.remove(linkedin_temp_path)

        for certificate in certification_temp_paths:
            path = certificate["path"]

            if os.path.exists(path):
                os.remove(path)
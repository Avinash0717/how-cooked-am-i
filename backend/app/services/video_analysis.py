import cv2


def analyze_video_technical_metadata(
    video_path: str,
) -> dict:
    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError("Could not open the video.")

    try:
        width = int(
            video.get(cv2.CAP_PROP_FRAME_WIDTH)
        )
        height = int(
            video.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )
        fps = video.get(cv2.CAP_PROP_FPS)

        frame_count = video.get(
            cv2.CAP_PROP_FRAME_COUNT
        )

        duration = (
            frame_count / fps
            if fps > 0
            else 0
        )

        brightness_values = []
        sharpness_values = []

        sample_count = 10

        for index in range(sample_count):
            position = (
                index / max(sample_count - 1, 1)
            )

            video.set(
                cv2.CAP_PROP_POS_MSEC,
                position * duration * 1000,
            )

            success, frame = video.read()

            if not success:
                continue

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY,
            )

            brightness = float(
                gray.mean()
            )

            sharpness = float(
                cv2.Laplacian(
                    gray,
                    cv2.CV_64F,
                ).var()
            )

            brightness_values.append(
                brightness
            )

            sharpness_values.append(
                sharpness
            )

        average_brightness = (
            sum(brightness_values)
            / len(brightness_values)
            if brightness_values
            else 0
        )

        average_sharpness = (
            sum(sharpness_values)
            / len(sharpness_values)
            if sharpness_values
            else 0
        )

        return {
            "width": width,
            "height": height,
            "fps": round(fps, 2),
            "averageBrightness": round(
                average_brightness,
                2,
            ),
            "averageSharpness": round(
                average_sharpness,
                2,
            ),
        }

    finally:
        video.release()
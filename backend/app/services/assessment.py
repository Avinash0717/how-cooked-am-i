from app.schemas import ProfileData
from app.services.llm import generate_assessment


def build_evidence_package(
    profile: ProfileData,
) -> dict:
    """
    Convert the submitted profile into a clean,
    structured package that can be passed to the LLM.
    """

    evidence = {
        "targetRole": profile.targetRole,
        "academic": {},
        "documents": {},
        "introductionVideo": None,
    }

    # -------------------------
    # Academic information
    # -------------------------

    if profile.collegeCgpa is not None:
        evidence["academic"]["collegeCgpa"] = (
            profile.collegeCgpa
        )

    if profile.tenthPercentage is not None:
        evidence["academic"]["tenthPercentage"] = (
            profile.tenthPercentage
        )

    if profile.twelfthPercentage is not None:
        evidence["academic"]["twelfthPercentage"] = (
            profile.twelfthPercentage
        )

    # -------------------------
    # Resume
    # -------------------------

    if profile.resume is not None:
        evidence["documents"]["resume"] = {
            "fileName": profile.resume.fileName,
            "received": profile.resume.received,
        }

    # -------------------------
    # Certifications
    # -------------------------

    if profile.certifications:
        evidence["documents"]["certifications"] = [
            {
                "fileName": certification.fileName,
                "fileType": certification.fileType,
                "received": certification.received,
            }
            for certification in profile.certifications
        ]

    # -------------------------
    # LinkedIn
    # -------------------------

    if profile.linkedin is not None:
        evidence["documents"]["linkedin"] = {
            "fileName": profile.linkedin.fileName,
            "fileType": profile.linkedin.fileType,
            "received": profile.linkedin.received,
        }

    # -------------------------
    # Introduction video
    # -------------------------

    if profile.introductionVideo is not None:
        video = profile.introductionVideo

        evidence["introductionVideo"] = {
            "fileName": video.fileName,
            "fileType": video.fileType,
            "durationSeconds": video.durationSeconds,
            "transcript": video.transcript,

            "technicalMetadata": {
                "width": video.technicalMetadata.width,
                "height": video.technicalMetadata.height,
                "fps": video.technicalMetadata.fps,
                "averageBrightness": (
                    video.technicalMetadata.averageBrightness
                ),
                "averageSharpness": (
                    video.technicalMetadata.averageSharpness
                ),
            },

            "visualMetadata": (
                {
                    "background": (
                        video.visualMetadata.background
                    ),
                    "attire": (
                        video.visualMetadata.attire
                    ),
                    "framing": (
                        video.visualMetadata.framing
                    ),
                    "lighting": (
                        video.visualMetadata.lighting
                    ),
                    "visiblePresentation": (
                        video.visualMetadata.visible_presentation
                    ),
                    "overallVisualProfessionalism": (
                        video.visualMetadata
                        .overall_visual_professionalism
                    ),
                }
                if video.visualMetadata is not None
                else None
            ),
        }

    return evidence


def build_assessment_data(
    profile: ProfileData,
    document_parts: list | None = None,
) -> dict:

    evidence = build_evidence_package(profile)

    report = generate_assessment(
        target_role=profile.targetRole,
        evidence_package=evidence,
        document_parts=document_parts,
    )

    return {
        "targetRole": profile.targetRole,

        "submittedData": {
            "collegeCgpa": profile.collegeCgpa,
            "tenthPercentage": profile.tenthPercentage,
            "twelfthPercentage": profile.twelfthPercentage,

            "resume": (
                profile.resume.model_dump()
                if profile.resume
                else None
            ),

            "certifications": [
                certification.model_dump()
                for certification in profile.certifications
            ],

            "introductionVideo": (
                profile.introductionVideo.model_dump()
                if profile.introductionVideo
                else None
            ),

            "linkedin": (
                profile.linkedin.model_dump()
                if profile.linkedin
                else None
            ),
        },

        "report": report,
    }
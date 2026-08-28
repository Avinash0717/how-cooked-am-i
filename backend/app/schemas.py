from pydantic import BaseModel, Field, model_validator
from typing import Literal


class ResumeData(BaseModel):
    fileName: str
    received: bool


class CertificationData(BaseModel):
    fileName: str
    fileType: str
    received: bool


class VideoTechnicalMetadata(BaseModel):
    width: int
    height: int
    fps: float
    averageBrightness: float
    averageSharpness: float


class VisualMetadata(BaseModel):
    background: str
    attire: str
    framing: str
    lighting: str
    visible_presentation: str
    overall_visual_professionalism: str


class IntroductionVideoData(BaseModel):
    fileName: str
    fileType: str
    durationSeconds: float
    transcript: str
    technicalMetadata: VideoTechnicalMetadata
    visualMetadata: VisualMetadata | None = None
    received: bool

class LinkedInData(BaseModel):
    fileName: str
    fileType: str
    received: bool


class ProfileData(BaseModel):
    targetRole: str = Field(min_length=1)

    collegeCgpa: float | None = Field(
        default=None,
        ge=0,
        le=10,
    )

    tenthPercentage: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )

    twelfthPercentage: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )

    resume: ResumeData | None = None

    certifications: list[CertificationData] = Field(
        default_factory=list
    )

    introductionVideo: IntroductionVideoData | None = None

    linkedin: LinkedInData | None = None

    @model_validator(mode="after")
    def validate_at_least_one_field(self):

        if all(
            field is None
            for field in [
                self.collegeCgpa,
                self.tenthPercentage,
                self.twelfthPercentage,
                self.resume,
                self.introductionVideo,
                self.linkedin,
            ]
        ) and not self.certifications:

            raise ValueError(
                "At least one profile field must be provided."
            )

        return self


class SubmittedData(BaseModel):
    collegeCgpa: float | None = None

    tenthPercentage: float | None = None

    twelfthPercentage: float | None = None

    resume: ResumeData | None = None

    certifications: list[CertificationData] = Field(
        default_factory=list
    )

    introductionVideo: IntroductionVideoData | None = None

    linkedin: LinkedInData | None = None



class AssessmentScore(BaseModel):
    score: float = Field(ge=0, le=100)
    summary: str


class InputAssessment(BaseModel):
    field: str
    score: float = Field(ge=0, le=100)
    summary: str
    evidence: list[str] = Field(default_factory=list)


class AssessmentArea(BaseModel):
    title: str
    score: float = Field(ge=0, le=100)
    summary: str
    evidence: list[str] = Field(default_factory=list)


class AssessmentStrength(BaseModel):
    title: str
    explanation: str
    evidence: list[str] = Field(default_factory=list)


class AssessmentWeakness(BaseModel):
    title: str
    explanation: str
    evidence: list[str] = Field(default_factory=list)


class AssessmentRecommendation(BaseModel):
    priority: str
    action: str
    reason: str


class AssessmentReport(BaseModel):
    # --------------------------------
    # Overall result
    # --------------------------------

    overallScore: float = Field(ge=0, le=100)

    careerStatus: Literal[
        "COOKING",
        "STILL COOKING",
        "GETTING COOKED",
        "COOKED",
    ]

    verdict: str

    summary: str

    # --------------------------------
    # Score for every submitted input
    # --------------------------------

    inputAssessments: list[InputAssessment] = Field(
        default_factory=list
    )

    # --------------------------------
    # Role-specific evaluation
    # --------------------------------

    roleFit: AssessmentScore

    assessmentAreas: list[AssessmentArea] = Field(
        default_factory=list
    )

    # --------------------------------
    # Diagnosis
    # --------------------------------

    strengths: list[AssessmentStrength] = Field(
        default_factory=list
    )

    weaknesses: list[AssessmentWeakness] = Field(
        default_factory=list
    )

    # --------------------------------
    # What the candidate should do
    # --------------------------------

    recommendations: list[AssessmentRecommendation] = Field(
        default_factory=list
    )

    # --------------------------------
    # Evidence that would improve
    # --------------------------------

    missingEvidence: list[str] = Field(
        default_factory=list
    )



class AssessmentData(BaseModel):
    targetRole: str
    submittedData: SubmittedData
    report: AssessmentReport | None = None


class AssessmentResponse(BaseModel):
    success: bool
    assessmentData: AssessmentData
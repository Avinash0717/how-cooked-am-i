export interface ProfileData {
  targetRole: string;
  collegeCgpa: number | null;
  tenthPercentage: number | null;
  twelfthPercentage: number | null;
  resume: File | null;
  certifications: File[];
  introductionVideo: File | null;
  linkedin: File | null;
}

export interface ResumeData {
  fileName: string;
  received: boolean;
}

export interface CertificationData {
  fileName: string;
  fileType: string;
  received: boolean;
}

export interface VideoTechnicalMetadata {
  width: number;
  height: number;
  fps: number;
  averageBrightness: number;
  averageSharpness: number;
}

export interface VideoVisualMetadata {
  frameObservations: string[];
}

export interface IntroductionVideoData {
  fileName: string;
  fileType: string;
  durationSeconds: number;
  transcript: string;
  technicalMetadata: VideoTechnicalMetadata;
  visualMetadata: VideoVisualMetadata;
  received: boolean;
}

export interface LinkedInData {
  fileName: string;
  fileType: string;
  received: boolean;
}

export interface SubmittedData {
  collegeCgpa: number | null;
  tenthPercentage: number | null;
  twelfthPercentage: number | null;
  resume: ResumeData | null;
  certifications: CertificationData[];
  introductionVideo: IntroductionVideoData | null;
  linkedin: LinkedInData | null;
}

export interface AssessmentScore {
  score: number;
  summary: string;
}

export interface InputAssessment {
  field: string;
  score: number;
  summary: string;
  evidence: string[];
}

export interface AssessmentArea {
  title: string;
  score: number;
  summary: string;
  evidence: string[];
}

export interface AssessmentStrength {
  title: string;
  explanation: string;
  evidence: string[];
}

export interface AssessmentWeakness {
  title: string;
  explanation: string;
  evidence: string[];
}

export interface AssessmentRecommendation {
  priority: string;
  action: string;
  reason: string;
}

export interface AssessmentReport {
  overallScore: number;

  careerStatus:
    | "COOKING"
    | "STILL COOKING"
    | "GETTING COOKED"
    | "COOKED";

  verdict: string;
  summary: string;

  inputAssessments: InputAssessment[];

  roleFit: AssessmentScore;

  assessmentAreas: AssessmentArea[];

  strengths: AssessmentStrength[];

  weaknesses: AssessmentWeakness[];

  recommendations: AssessmentRecommendation[];

  missingEvidence: string[];
}

export interface AssessmentData {
  targetRole: string;
  submittedData: SubmittedData;
  report: AssessmentReport | null;
}

export interface AnalysisResponse {
  success: boolean;
  assessmentData: AssessmentData;
}
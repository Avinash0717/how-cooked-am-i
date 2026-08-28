import {
  AnalysisResponse,
  ProfileData,
} from "@/types/profile";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export async function sendProfileForAnalysis(
  profile: ProfileData,
): Promise<AnalysisResponse> {
  const formData = new FormData();

  formData.append(
    "targetRole",
    profile.targetRole,
  );

  if (profile.collegeCgpa !== null) {
    formData.append(
      "collegeCgpa",
      String(profile.collegeCgpa),
    );
  }

  if (profile.tenthPercentage !== null) {
    formData.append(
      "tenthPercentage",
      String(profile.tenthPercentage),
    );
  }

  if (profile.twelfthPercentage !== null) {
    formData.append(
      "twelfthPercentage",
      String(profile.twelfthPercentage),
    );
  }

  if (profile.resume) {
    formData.append(
      "resume",
      profile.resume,
    );
  }

  for (const certification of profile.certifications) {
    formData.append(
      "certifications",
      certification,
    );
  }

  if (profile.introductionVideo) {
    formData.append(
      "introductionVideo",
      profile.introductionVideo,
    );
  }

  if (profile.linkedin) {
    formData.append(
      "linkedin",
      profile.linkedin,
    );
  }

  const response = await fetch(
    `${API_URL}/api/analyze`,
    {
      method: "POST",
      body: formData,
    },
  );

  if (!response.ok) {
    let message =
      "The server could not analyze your profile.";

    try {
      const errorData = await response.json();

      if (errorData.detail) {
        message =
          typeof errorData.detail === "string"
            ? errorData.detail
            : JSON.stringify(errorData.detail);
      }
    } catch {
      // Keep the default error message.
    }

    throw new Error(message);
  }

  return response.json();
}
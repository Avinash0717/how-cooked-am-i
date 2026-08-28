import { AnalysisResponse } from "@/types/profile";

export async function receiveAnalysis(
  response: Response,
): Promise<AnalysisResponse> {
  let data: unknown;

  try {
    data = await response.json();
  } catch {
    throw new Error("Backend returned an invalid response.");
  }

  if (!response.ok) {
    const errorMessage =
      typeof data === "object" &&
      data !== null &&
      "detail" in data &&
      typeof data.detail === "string"
        ? data.detail
        : "The analysis request failed.";

    throw new Error(errorMessage);
  }

  return data as AnalysisResponse;
}
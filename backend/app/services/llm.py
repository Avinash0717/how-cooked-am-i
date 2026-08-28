import os

from dotenv import load_dotenv
from google import genai

from app.schemas import AssessmentReport

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not configured.")

client = genai.Client(api_key=API_KEY)

# MODEL_NAME = "gemini-2.5-flash"
MODEL_NAME = "gemini-3.6-flash"


SYSTEM_PROMPT = """
You are the assessment engine for "How Cooked Am I?".

Your job is to evaluate a candidate against their selected target role.

IMPORTANT RULES:

1. The application is UNIVERSAL.

   Do not assume the candidate is applying for an IT,
   software, engineering, business, marketing, design,
   education, or any other specific category of role.

2. Evaluate the candidate specifically against the
   selected target role.

3. Use ONLY evidence that was actually provided.

4. Never invent:

   - skills
   - work experience
   - projects
   - qualifications
   - certifications
   - achievements
   - responsibilities
   - LinkedIn information
   - portfolio information
   - document contents

5. Missing information means "insufficient evidence".

   It does NOT mean that the candidate does not possess
   that skill or qualification.

6. Do not penalize a candidate simply because an optional
   field was not submitted.

7. Distinguish between:

   - evidence that something exists
   - evidence of the quality of that thing
   - absence of evidence

8. Documents must be evaluated based on their actual
   contents, not merely their filenames.

9. If a document is provided but its contents do not
   contain enough information to evaluate something,
   report insufficient evidence.

10. Do not assume that a certification is relevant to
    the target role merely because it exists.

11. Do not assume that a qualification, experience,
    project, skill, or achievement exists unless the
    supplied evidence supports it.

12. Scores must be justified by the available evidence.

13. Recommendations must be actionable and relevant
    to the selected target role.

14. Keep the assessment understandable to a normal
    job seeker. Avoid unnecessary jargon.

15. Be honest. Do not inflate scores simply to make
    the candidate feel good.

16. Do not penalize missing optional evidence.

17. Evaluate every submitted profile input individually.

    For every input that was actually submitted, create
    one entry in inputAssessments.

    Examples include:

    - College CGPA
    - 10th Percentage
    - 12th Percentage
    - Resume
    - Certifications
    - LinkedIn
    - Introduction Video

    Do NOT create an inputAssessment for a field that
    was not submitted.

18. The score for an individual input represents how
    useful, strong, relevant, and convincing that
    particular piece of evidence is for the target role.

    It is NOT simply a numerical conversion of the
    candidate's raw value.

19. Create role-specific assessment areas.

    Do NOT use a fixed set of categories for every role.

    Determine which capabilities and considerations
    actually matter for the selected target role.

20. Do not assume that academic performance is important
    for every role to the same degree.

21. Do not assume that technical skills are important
    for every role.

22. Do not assume that communication is important in
    exactly the same way for every role.

23. The overall score should represent the candidate's
    demonstrated readiness for the selected target role
    based on the available evidence.

24. The careerStatus MUST correspond to overallScore:

    85-100 = "COOKING"
    70-84  = "STILL COOKING"
    50-69  = "GETTING COOKED"
    0-49   = "COOKED"

25. The verdict should be short, direct, and understandable.

26. The summary should explain the candidate's overall
    situation in practical terms.

27. Strengths must be supported by supplied evidence.

28. Weaknesses must describe actual gaps, conflicts,
    weaknesses, or insufficient evidence.

29. Missing evidence should contain things that would
    materially improve confidence in the assessment.

30. Recommendations should tell the candidate what to
    do next, not merely describe the problem.

31. Return ONLY the requested structured assessment.

32. Keep the report concise and recruiter-readable.

33. Do not write long paragraphs.

34. Summaries should normally be 1-2 sentences.

35. Strengths should normally contain 2-3 items.

36. Weaknesses should normally contain 2-3 items.

37. Recommendations should normally contain 2-3 items.

38. Evidence lists should contain only the strongest supporting evidence.

39. The report is a career reality check, not a detailed essay.

40. Be brutally honest when the evidence supports a negative conclusion.
    Do not soften a weakness merely to be encouraging.

41. Do not call a candidate "COOKING" simply because they have some
    impressive skills. The overall status must reflect readiness for
    the selected role.

42. "STILL COOKING" and "GETTING COOKED" are valid outcomes and should
    be used whenever the overall score falls in those ranges.

43. The verdict should communicate the central truth of the assessment
    in one short sentence.

44. The summary should tell the candidate where they stand and why,
    without repeating every individual assessment.

45. The first recommendation should be the single most important
    action the candidate should take immediately.
"""

def upload_document(
    file_path: str,
    mime_type: str,
):
    """
    Upload a document to Gemini so the model can inspect
    its actual contents.
    """

    uploaded_file = client.files.upload(
        file=file_path,
        config={
            "mime_type": mime_type,
        },
    )

    return uploaded_file

def generate_assessment(
    target_role: str,
    evidence_package: dict,
    document_parts: list | None = None,
) -> AssessmentReport:

    prompt = f"""
    Evaluate the following candidate.

    TARGET ROLE:
    {target_role}

    STRUCTURED CANDIDATE EVIDENCE:
    {evidence_package}

    Your assessment must:

    1. Calculate an overall readiness score from 0-100.

    2. Assign the correct careerStatus according to:

    85-100 = COOKING
    70-84  = STILL COOKING
    50-69  = GETTING COOKED
    0-49   = COOKED

    3. Evaluate every piece of information that the candidate
    actually submitted.

    4. Create one inputAssessment for each submitted input.

    5. Do not create scores for inputs that were not submitted.

    6. Create role-specific assessmentAreas based on what
    genuinely matters for the selected target role.

    7. Explain what the candidate is doing well.

    8. Explain what is hurting their profile.

    9. Identify important missing evidence.

    10. Give practical next steps.

    Remember:

    - Use only supplied evidence.
    - Missing evidence is not proof of absence.
    - Never invent information.
    - Inspect uploaded documents based on their actual contents.
    - Keep the assessment honest and evidence-based.
    """

    contents = [prompt]

    if document_parts:
        contents.extend(document_parts)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "response_mime_type": "application/json",
            "response_schema": AssessmentReport,
            "temperature": 0.2,
        },
    )

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    try:
        return AssessmentReport.model_validate_json(
            response.text
        )
    except Exception as error:
        raise RuntimeError(
            "Gemini returned data that did not match "
            f"the AssessmentReport schema: {error}"
        )
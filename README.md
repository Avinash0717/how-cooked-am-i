

````markdown
# How Cooked Am I?

> **The uncomfortably honest career check.**

How Cooked Am I is an AI-powered career readiness assessment platform that evaluates how prepared a candidate is for their target role based on the information they choose to submit.

Instead of judging a candidate from a single resume, the application can combine:

- Target job role
- College CGPA
- 10th percentage
- 12th percentage
- Resume
- Certificates
- Introduction video
- LinkedIn profile export

The submitted information is processed through a combination of document processing, speech-to-text, computer vision, and generative AI to produce an overall career-readiness assessment.

The result is presented as a simple, intentionally blunt **"cooked" score** with strengths, weaknesses, recommendations, and a detailed score breakdown.

---

## Features

### Profile Assessment

Users can provide their academic and professional information and select the role they are targeting.

### Resume Analysis

PDF resumes can be uploaded and analyzed as part of the candidate profile.

### Certificate Analysis

Multiple certificates can be submitted in common document/image formats.

Supported formats include:

- PDF
- JPG
- JPEG
- PNG
- WEBP

### Introduction Video Analysis

Candidates can upload an introduction video.

The system can process the video for:

- Speech transcription
- Visual presentation
- Professional appearance
- Background/environment
- Attire
- Camera framing
- Lighting

The visual analysis pipeline uses a lightweight vision-language model, while speech is processed using Whisper.

### LinkedIn Profile Analysis

A LinkedIn profile export can be uploaded as a PDF and included in the assessment.

### AI Career Assessment

The collected information is passed through an AI assessment pipeline to generate:

- Overall score
- Career status
- Summary
- Strengths
- Weaknesses
- Priority recommendation
- Category-wise score breakdown

The application intentionally presents the result in a direct and informal "cooked vs. cooking" format rather than as a conventional academic score.

---

## Tech Stack

### Frontend

- Next.js
- React
- TypeScript
- CSS
- Lucide React icons

### Backend

- Python
- FastAPI
- Pydantic
- Uvicorn

### AI / Machine Learning

- Google Gemini
- Hugging Face Transformers
- SmolVLM
- Faster-Whisper
- PyTorch
- Pillow

### Media Processing

- OpenCV
- FFmpeg-compatible video processing through the media pipeline

---

## Project Structure

```text
How-Cooked-Am-I/
│
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   ├── assessment.py
│   │   │   ├── llm.py
│   │   │   ├── transcription.py
│   │   │   ├── video_analysis.py
│   │   │   └── vision_analysis.py
│   │   │
│   │   ├── main.py
│   │   └── schemas.py
│   │
│   ├── requirements.txt
│   ├── .env
│   └── .gitignore
│
├── frontend/
│   ├── app/
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx
│   │
│   ├── api/
│   │   ├── receiver.ts
│   │   └── sender.ts
│   │
│   ├── components/
│   │   ├── CertificationInput.tsx
│   │   ├── CgpaInput.tsx
│   │   ├── IntroductionVideoInput.tsx
│   │   ├── LinkedinInput.tsx
│   │   ├── PercentageInput.tsx
│   │   ├── ReportModal.tsx
│   │   ├── ResumeInput.tsx
│   │   └── RoleSelector.tsx
│   │
│   ├── types/
│   │   └── profile.ts
│   │
│   ├── package.json
│   └── .env.local
│
└── README.md
````

---

# How It Works

The application follows a multi-stage assessment pipeline.

```text
                   ┌──────────────────────┐
                   │      User Profile    │
                   └──────────┬───────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
              ▼               ▼               ▼
        Academic Data     Documents        Media
              │               │               │
              │        ┌──────┴──────┐   ┌────┴─────┐
              │        │             │   │          │
              │      Resume     Certificates  Video
              │        │             │   │          │
              │        └──────┬──────┘   │          │
              │               │          │          │
              │               ▼          ▼          ▼
              │          Document Analysis     Video Analysis
              │                                  │
              │                         ┌────────┴────────┐
              │                         │                 │
              │                   Transcription     Vision Analysis
              │                         │                 │
              └─────────────────────────┼─────────────────┘
                                        │
                                        ▼
                              ┌─────────────────────┐
                              │ Assessment Pipeline │
                              └──────────┬──────────┘
                                         │
                                         ▼
                              ┌─────────────────────┐
                              │ Generative AI       │
                              │ Career Assessment   │
                              └──────────┬──────────┘
                                         │
                                         ▼
                              ┌─────────────────────┐
                              │     Final Report    │
                              │                     │
                              │ Score               │
                              │ Status              │
                              │ Strengths           │
                              │ Weaknesses          │
                              │ Recommendation      │
                              │ Score Breakdown     │
                              └─────────────────────┘
```

---

# AI Pipeline

## 1. Profile Collection

The frontend collects the candidate's target role and optional supporting information.

The user is not required to provide every field. The assessment is based only on the information submitted.

---

## 2. Document Processing

Uploaded documents are processed by the backend before being passed into the assessment pipeline.

The system can use information from:

* Resume
* Certificates
* LinkedIn profile export

This allows the assessment to consider both academic information and practical evidence of skills and experience.

---

## 3. Video Processing

For introduction videos, the backend extracts representative frames and processes the video's audio.

### Speech

The audio is transcribed using **Faster-Whisper**.

The resulting transcript can be used as part of the candidate's assessment.

### Visual Analysis

Representative video frames are analyzed using a lightweight vision-language model.

The visual pipeline considers observable characteristics such as:

* Background
* Attire
* Camera framing
* Lighting
* Visible presentation
* Overall visual professionalism

The system is designed to avoid making assumptions about information that cannot actually be observed.

---

## 4. Assessment Generation

The processed candidate information is combined into a structured assessment.

The generative AI layer produces the final career-readiness report.

The assessment includes:

```text
Overall Score
      │
      ├── Career Status
      │
      ├── Summary
      │
      ├── Strengths
      │
      ├── Weaknesses
      │
      ├── Priority Recommendation
      │
      └── Score Breakdown
```

---

# Career Status

The application uses a deliberately informal status system.

Depending on the resulting assessment, a candidate may be categorized along the lines of:

* **Cooking**
* **Still Cooking**
* **Getting Cooked**
* **Cooked**

The terminology is intentionally humorous and is not intended to represent an objective measurement of employability.

---

# Running the Project Locally

## Prerequisites

Make sure the following are installed:

* Python 3.10+
* Node.js 18+
* npm
* Git

Depending on your operating system, additional media libraries such as FFmpeg may also be required for video processing.

---

# Backend Setup

Open a terminal in the project root.

```bash
cd backend
```

Create a virtual environment:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside `backend/`.

Example:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Add any other environment variables required by your local configuration.

Start the backend:

```bash
uvicorn app.main:app --reload
```

The API will normally be available at:

```text
http://localhost:8000
```

FastAPI's interactive API documentation is available at:

```text
http://localhost:8000/docs
```

---

# Frontend Setup

Open another terminal.

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create `.env.local` if required by the frontend configuration.

Then start the development server:

```bash
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:3000
```

Open the application in your browser:

```text
http://localhost:3000
```

---

# Environment Variables

Do **not** commit API keys or other secrets to Git.

Example backend environment file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Example frontend environment file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Use the exact variable names expected by the current source code if your local configuration differs.

---

# API

The frontend communicates with the FastAPI backend through the analysis API.

The primary workflow is:

```text
Frontend
   │
   │ multipart/form-data
   ▼
POST /api/analyze
   │
   ├── Profile information
   ├── Resume
   ├── Certificates
   ├── Introduction video
   └── LinkedIn export
   │
   ▼
Processing Pipeline
   │
   ▼
Assessment
   │
   ▼
JSON Report
   │
   ▼
Frontend Report Modal
```

The backend also exposes the automatically generated FastAPI documentation at:

```text
http://localhost:8000/docs
```

---

# Example Assessment Flow

A typical user session looks like this:

```text
1. Select target role
        ↓
2. Enter academic information
        ↓
3. Upload resume
        ↓
4. Upload certificates
        ↓
5. Upload introduction video
        ↓
6. Upload LinkedIn export
        ↓
7. Submit profile
        ↓
8. Backend processes submitted evidence
        ↓
9. AI generates assessment
        ↓
10. Report appears in the frontend
```

All fields are optional except where required by the application to perform an assessment.

---

# Design Philosophy

The project intentionally uses a dark, minimal interface with a high-contrast lime accent.

The visual language is built around the idea of a **career reality check** rather than a traditional resume analyzer.

The interface aims to be:

* Minimal
* Direct
* Slightly provocative
* Easy to understand
* Focused on the assessment rather than the form itself

The "cooked" terminology is part of the product identity and is intended to make an otherwise serious career assessment more approachable.

---

# Important Notes

### AI-generated assessment

The assessment is generated using AI and should not be treated as an authoritative prediction of employment outcomes.

A high or low score does not guarantee or prevent employment.

### Submitted information

The quality of the assessment depends heavily on the information submitted by the candidate.

Missing information may result in a less comprehensive assessment.

### Video analysis

Visual analysis is based only on observable characteristics in the submitted video. It should not be interpreted as a judgment of personality, identity, character, or protected characteristics.

### Privacy

Do not upload sensitive personal documents when running an untrusted or publicly deployed instance of the application.

For production deployment, appropriate authentication, storage controls, encryption, retention policies, and privacy protections should be implemented.

---

# Development

### Frontend

Run the Next.js development server:

```bash
cd frontend
npm run dev
```

### Backend

Run the FastAPI development server:

```bash
cd backend
uvicorn app.main:app --reload
```

### Production frontend build

```bash
cd frontend
npm run build
npm start
```

---

# Future Improvements

Potential improvements include:

* More detailed role-specific scoring
* Additional job-role profiles
* Better resume parsing
* More comprehensive certificate verification
* Improved LinkedIn profile extraction
* More advanced video/audio analysis
* Persistent user profiles
* Assessment history
* Authentication
* Database-backed storage
* Production deployment
* Automated testing
* Improved model evaluation and calibration

---

# Disclaimer

**How Cooked Am I? is an experimental AI-powered career assessment project.**

Its scores and recommendations are generated from submitted information and AI analysis. They are intended for informational and entertainment purposes and should not be treated as professional career advice, hiring decisions, or guarantees of employment.

---

## License

This project is currently intended as a personal/academic project.

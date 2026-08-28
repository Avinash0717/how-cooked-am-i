"use client";

import { useState } from "react";

import {
  ArrowRight,
  Flame,
  Sparkles,
  ShieldCheck,
} from "lucide-react";

import { sendProfileForAnalysis } from "@/api/sender";

import RoleSelector from "@/components/RoleSelector";
import CgpaInput from "@/components/CgpaInput";
import ReportModal from "@/components/ReportModal";
import PercentageInput from "@/components/PercentageInput";
import ResumeInput from "@/components/ResumeInput";
import CertificationInput from "@/components/CertificationInput";
import IntroductionVideoInput from "@/components/IntroductionVideoInput";
import LinkedInInput from "@/components/LinkedInInput";

import {
  AssessmentReport,
  ProfileData,
} from "@/types/profile";

export default function Home() {
  const [profile, setProfile] = useState<ProfileData>({
    targetRole: "Software Engineer",
    collegeCgpa: null,
    tenthPercentage: null,
    twelfthPercentage: null,
    resume: null,
    certifications: [],
    introductionVideo: null,
    linkedin: null,
  });

  const [report, setReport] =
    useState<AssessmentReport | null>(null);

  const [isAnalyzing, setIsAnalyzing] =
    useState(false);

  const [error, setError] =
    useState<string | null>(null);

  const updateProfile = <K extends keyof ProfileData>(
    key: K,
    value: ProfileData[K],
  ) => {
    setProfile((current) => ({
      ...current,
      [key]: value,
    }));
  };

  const hasProfileData =
    profile.collegeCgpa !== null ||
    profile.tenthPercentage !== null ||
    profile.twelfthPercentage !== null ||
    profile.resume !== null ||
    profile.certifications.length > 0 ||
    profile.introductionVideo !== null ||
    profile.linkedin !== null;

  const handleAnalyze = async () => {
    if (!hasProfileData || isAnalyzing) {
      return;
    }

    setError(null);
    setIsAnalyzing(true);

    try {
      const response =
        await sendProfileForAnalysis(profile);

      if (
        !response.success ||
        !response.assessmentData.report
      ) {
        throw new Error(
          "The backend could not generate the report.",
        );
      }

      setReport(response.assessmentData.report);
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : "Something went wrong while analyzing your profile.",
      );
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <main className="site-shell">
      <div className="background-grid" />
      <div className="background-glow glow-one" />
      <div className="background-glow glow-two" />

      {/* =====================================================
          NAVBAR
          ===================================================== */}

      <nav className="navbar">
        <div className="brand">
          <div className="brand-mark">
            <Flame size={18} />
          </div>

          <span>How Cooked Am I?</span>
        </div>

        <div className="nav-status">
          <span className="status-dot" />
          Career reality check
        </div>
      </nav>

      {/* =====================================================
          HERO + ASSESSMENT
          ===================================================== */}

      <section className="hero-section">
        {/* LEFT SIDE */}
        <div className="hero-copy">
          <div className="hero-copy-inner">
            <div className="eyebrow">
              <Sparkles size={14} />
              THE UNCOMFORTABLY HONEST CAREER CHECK
            </div>

            <h1>
              Are you
              <span className="hero-highlight">
                {" "}cooking{" "}
              </span>
              or
              <span className="hero-muted">
                {" "}cooked?
              </span>
            </h1>

            <p className="hero-description">
              Drop whatever you've got. Education, resume,
              projects, certificates, professional profiles —
              we'll figure out how ready you actually look
              for the career you're chasing.
            </p>
          </div>
        </div>

        {/* RIGHT SIDE */}
        <div className="assessment-card">
          <div className="card-header">
            <div>
              <p className="card-kicker">
                START YOUR CHECK
              </p>

              <h2>Build your profile</h2>
            </div>

            <div className="card-security">
              <ShieldCheck size={15} />
              <span>At least one input</span>
            </div>
          </div>

          <div className="form-fields">
            <RoleSelector
              value={profile.targetRole}
              onChange={(value) =>
                updateProfile("targetRole", value)
              }
            />

            <CgpaInput
              value={profile.collegeCgpa}
              onChange={(value) =>
                updateProfile("collegeCgpa", value)
              }
            />

            <PercentageInput
              label="10th Percentage"
              value={profile.tenthPercentage}
              onChange={(value) =>
                updateProfile("tenthPercentage", value)
              }
              placeholder="e.g. 91.5"
            />

            <PercentageInput
              label="12th Percentage"
              value={profile.twelfthPercentage}
              onChange={(value) =>
                updateProfile("twelfthPercentage", value)
              }
              placeholder="e.g. 88.2"
            />

            <ResumeInput
              value={profile.resume}
              onChange={(value) =>
                updateProfile("resume", value)
              }
            />

            <CertificationInput
              value={profile.certifications}
              onChange={(value) =>
                updateProfile("certifications", value)
              }
            />

            <IntroductionVideoInput
              value={profile.introductionVideo}
              onChange={(value) =>
                updateProfile("introductionVideo", value)
              }
            />

            <LinkedInInput
              value={profile.linkedin}
              onChange={(value) =>
                updateProfile("linkedin", value)
              }
            />
          </div>

          <button
            type="button"
            className="analyze-button"
            onClick={handleAnalyze}
            disabled={!hasProfileData || isAnalyzing}
          >
            <span>
              {isAnalyzing
                ? "Checking your profile..."
                : "Tell me how cooked I am"}
            </span>

            <ArrowRight size={19} />
          </button>

          {error && (
            <p className="api-error">
              {error}
            </p>
          )}

          <p className="card-footer">
            Your assessment will be based only on what
            you submit.
          </p>
        </div>
      </section>

      {/* =====================================================
          FOOTER
          ===================================================== */}

      <footer className="site-footer">
        <span>How Cooked Am I?</span>

        <span>
          Built for the brutally honest job hunt.
        </span>
      </footer>

      {/* =====================================================
          REPORT
          ===================================================== */}

      {report && (
        <ReportModal
          report={report}
          role={profile.targetRole}
          onClose={() => setReport(null)}
        />
      )}
    </main>
  );
}
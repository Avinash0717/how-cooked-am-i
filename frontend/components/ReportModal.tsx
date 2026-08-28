"use client";

import {
  ArrowUpRight,
  Check,
  Flame,
  X,
  XCircle,
} from "lucide-react";

import { AssessmentReport } from "@/types/profile";

interface ReportModalProps {
  report: AssessmentReport;
  role: string;
  onClose: () => void;
}

export default function ReportModal({
  report,
  role,
  onClose,
}: ReportModalProps) {
  const statusConfig = {
    COOKING: {
      label: "YOU'RE COOKING",
      className: "status-cooking",
      icon: <Flame size={16} />,
    },
    "STILL COOKING": {
      label: "STILL COOKING",
      className: "status-still-cooking",
      icon: <Flame size={16} />,
    },
    "GETTING COOKED": {
      label: "GETTING COOKED",
      className: "status-getting-cooked",
      icon: <ArrowUpRight size={16} />,
    },
    COOKED: {
      label: "YOU'RE COOKED",
      className: "status-cooked",
      icon: <XCircle size={16} />,
    },
  }[report.careerStatus];

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        className="report-modal"
        onClick={(event) => event.stopPropagation()}
      >
        <button
          type="button"
          className="modal-close"
          onClick={onClose}
          aria-label="Close report"
        >
          <X size={18} />
        </button>

        {/* HEADER */}
        <div className="report-topline">
          <span className="eyebrow">CAREER REALITY CHECK</span>

          <span className="report-role">
            {role}
          </span>
        </div>

        {/* SCORE + STATUS */}
        <div className="report-hero">
          <div className="overall-score">
            <p className="report-label">Your current score</p>

            <div className="score-row">
              <span className="score-number">
                {Math.round(report.overallScore)}
              </span>

              <span className="score-total">/100</span>
            </div>
          </div>

          <div className={`career-status ${statusConfig.className}`}>
            <div className="career-status-icon">
              {statusConfig.icon}
            </div>

            <div className="career-status-text">
              <span className="career-status-label">
                CURRENT STATUS
              </span>

              <strong>{statusConfig.label}</strong>
            </div>
          </div>
        </div>

        {/* SUMMARY */}
        <div className="report-summary">
          <p>{report.summary}</p>
        </div>

        {/* STRENGTHS / WEAKNESSES */}
        <div className="report-grid">
          <section className="report-section">
            <div className="section-heading">
              <Check size={15} />
              <h3>What's working</h3>
            </div>

            <ul className="short-list">
              {report.strengths.slice(0, 3).map((item, index) => (
                <li key={`${item.title}-${index}`}>
                  {item.title}
                </li>
              ))}
            </ul>
          </section>

          <section className="report-section">
            <div className="section-heading">
              <ArrowUpRight size={15} />
              <h3>Needs work</h3>
            </div>

            <ul className="short-list">
              {report.weaknesses.slice(0, 3).map((item, index) => (
                <li key={`${item.title}-${index}`}>
                  {item.title}
                </li>
              ))}
            </ul>
          </section>
        </div>

        {/* IMMEDIATE RECOMMENDATION */}
        {report.recommendations.length > 0 && (
          <section className="recommendation-box">
            <div className="section-heading">
              <ArrowUpRight size={15} />
              <h3>What you should do now</h3>
            </div>

            <div className="recommendation-content">
              <span className="recommendation-priority">
                {report.recommendations[0].priority}
              </span>

              <strong>
                {report.recommendations[0].action}
              </strong>

              <p>
                {report.recommendations[0].reason}
              </p>
            </div>
          </section>
        )}

        {/* SCORE BREAKDOWN */}
        <section className="score-breakdown">
          <div className="section-heading">
            <h3>Score breakdown</h3>
          </div>

          <div className="score-breakdown-list">
            {report.inputAssessments.map((item) => (
              <div
                className="submitted-score"
                key={item.field}
              >
                <div className="submitted-score-header">
                  <span>{item.field}</span>

                  <span>
                    {Math.round(item.score)}/100
                  </span>
                </div>

                <div className="score-bar">
                  <div
                    className="score-bar-fill"
                    style={{
                      width: `${Math.max(
                        0,
                        Math.min(100, item.score)
                      )}%`,
                    }}
                  />
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* DISCLAIMER */}
        <p className="report-disclaimer">
          Based only on the evidence you submitted. Missing evidence is not
          treated as proof that you lack a skill or qualification.
        </p>
      </div>
    </div>
  );
}
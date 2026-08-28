"use client";

import { FileText, Upload, X } from "lucide-react";

interface ResumeInputProps {
  value: File | null;
  onChange: (value: File | null) => void;
}

export default function ResumeInput({
  value,
  onChange,
}: ResumeInputProps) {
  const handleFileChange = (
    event: React.ChangeEvent<HTMLInputElement>,
  ) => {
    const file = event.target.files?.[0];

    if (!file) {
      return;
    }

    if (file.type !== "application/pdf") {
      event.target.value = "";
      return;
    }

    onChange(file);
  };

  if (value) {
    return (
      <div className="field-group">
        <div className="field-heading">
          <label className="field-label">
            <FileText size={15} />
            Resume
          </label>

          <span className="optional-badge">
            Optional
          </span>
        </div>

        <div className="resume-file">
          <FileText size={20} />

          <span>{value.name}</span>

          <button
            type="button"
            onClick={() => onChange(null)}
            aria-label="Remove resume"
          >
            <X size={17} />
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <FileText size={15} />
          Resume
        </label>

        <span className="optional-badge">
          Optional
        </span>
      </div>

      <label className="resume-upload">
        <Upload size={20} />

        <span>Upload your resume</span>

        <small>PDF only</small>

        <input
          type="file"
          accept="application/pdf"
          onChange={handleFileChange}
          hidden
        />
      </label>
    </div>
  );
}
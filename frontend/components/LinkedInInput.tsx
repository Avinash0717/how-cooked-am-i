"use client";

import { useState } from "react";
import { CiLinkedin } from "react-icons/ci";
import { X } from "lucide-react";

interface LinkedInInputProps {
  value: File | null;
  onChange: (value: File | null) => void;
}

export default function LinkedInInput({
  value,
  onChange,
}: LinkedInInputProps) {
  const [error, setError] = useState<string | null>(null);

  const handleFileChange = (
    event: React.ChangeEvent<HTMLInputElement>,
  ) => {
    const file = event.target.files?.[0];

    if (!file) {
      return;
    }

    setError(null);

    if (file.type !== "application/pdf") {
      setError("LinkedIn profile export must be a PDF file.");
      event.target.value = "";
      return;
    }

    onChange(file);
  };

  const removeFile = () => {
    onChange(null);
    setError(null);
  };

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <CiLinkedin size={16} />
          LinkedIn Profile Export
        </label>

        <span className="optional-badge">
          Optional
        </span>
      </div>

      {!value ? (
        <label className="linkedin-add">
          <CiLinkedin size={24} />

          <span>
            Add your LinkedIn profile export
          </span>

          <small>
            PDF only
          </small>

          <input
            type="file"
            accept="application/pdf,.pdf"
            onChange={handleFileChange}
            hidden
          />
        </label>
      ) : (
        <div className="linkedin-selected">
          <CiLinkedin size={22} />

          <div className="linkedin-info">
            <span>{value.name}</span>

            <small>
              {(value.size / (1024 * 1024)).toFixed(2)} MB
            </small>
          </div>

          <button
            type="button"
            onClick={removeFile}
            aria-label="Remove LinkedIn profile export"
          >
            <X size={16} />
          </button>
        </div>
      )}

      {error && (
        <p className="field-error">
          {error}
        </p>
      )}
    </div>
  );
}
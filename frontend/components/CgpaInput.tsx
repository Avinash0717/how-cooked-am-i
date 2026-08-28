"use client";

import { GraduationCap } from "lucide-react";

interface CgpaInputProps {
  value: number | null;
  onChange: (value: number | null) => void;
}

export default function CgpaInput({
  value,
  onChange,
}: CgpaInputProps) {
  const handleChange = (input: string) => {
    if (input === "") {
      onChange(null);
      return;
    }

    const numericValue = Number(input);

    if (!Number.isNaN(numericValue) && numericValue >= 0 && numericValue <= 10) {
      onChange(numericValue);
    }
  };

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <GraduationCap size={15} />
          College CGPA
        </label>

        <span className="optional-badge">Optional</span>
      </div>

      <div className="cgpa-input-wrapper">
        <input
          type="number"
          min="0"
          max="10"
          step="0.01"
          value={value ?? ""}
          onChange={(event) => handleChange(event.target.value)}
          placeholder="e.g. 8.42"
          className="field-input cgpa-input"
        />

        <span className="input-suffix">/ 10</span>
      </div>

      <p className="field-hint">
        Enter your current or final college CGPA.
      </p>
    </div>
  );
}
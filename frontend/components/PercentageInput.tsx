"use client";

import { GraduationCap } from "lucide-react";

interface PercentageInputProps {
  label: string;
  value: number | null;
  onChange: (value: number | null) => void;
  placeholder: string;
}

export default function PercentageInput({
  label,
  value,
  onChange,
  placeholder,
}: PercentageInputProps) {
  const handleChange = (input: string) => {
    if (input === "") {
      onChange(null);
      return;
    }

    const numericValue = Number(input);

    if (
      !Number.isNaN(numericValue) &&
      numericValue >= 0 &&
      numericValue <= 100
    ) {
      onChange(numericValue);
    }
  };

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <GraduationCap size={15} />
          {label}
        </label>

        <span className="optional-badge">Optional</span>
      </div>

      <div className="cgpa-input-wrapper">
        <input
          type="number"
          min="0"
          max="100"
          step="0.01"
          value={value ?? ""}
          onChange={(event) => handleChange(event.target.value)}
          placeholder={placeholder}
          className="field-input cgpa-input"
        />

        <span className="input-suffix">%</span>
      </div>

      <p className="field-hint">
        Enter your final percentage.
      </p>
    </div>
  );
}
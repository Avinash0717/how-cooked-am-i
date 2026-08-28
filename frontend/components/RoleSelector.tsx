"use client";

import { ChevronDown, BriefcaseBusiness } from "lucide-react";

interface RoleSelectorProps {
  value: string;
  onChange: (value: string) => void;
}

const roles = [
  "Software Engineer",
  "Full Stack Developer",
  "Frontend Developer",
  "Backend Developer",
  "Data Analyst",
  "Data Scientist",
  "Machine Learning Engineer",
  "AI Engineer",
];

export default function RoleSelector({
  value,
  onChange,
}: RoleSelectorProps) {
  return (
    <div className="field-group">
      <label className="field-label">
        <BriefcaseBusiness size={15} />
        Target role
      </label>

      <div className="select-wrapper">
        <select
          value={value}
          onChange={(event) => onChange(event.target.value)}
          className="field-input field-select"
        >
          {roles.map((role) => (
            <option key={role} value={role}>
              {role}
            </option>
          ))}
        </select>

        <ChevronDown
          size={18}
          className="select-icon"
          aria-hidden="true"
        />
      </div>
    </div>
  );
}
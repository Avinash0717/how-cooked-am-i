"use client";

import {
  FileText,
  Image as ImageIcon,
  Plus,
  X,
} from "lucide-react";

interface CertificationInputProps {
  value: File[];
  onChange: (value: File[]) => void;
}

const ALLOWED_TYPES = [
  "application/pdf",
  "image/jpeg",
  "image/png",
  "image/webp",
];

function getFileIcon(file: File) {
  if (file.type === "application/pdf") {
    return <FileText size={17} />;
  }

  return <ImageIcon size={17} />;
}

export default function CertificationInput({
  value,
  onChange,
}: CertificationInputProps) {
  const handleFiles = (
    event: React.ChangeEvent<HTMLInputElement>,
  ) => {
    const selectedFiles = Array.from(
      event.target.files ?? [],
    );

    const validFiles = selectedFiles.filter((file) =>
      ALLOWED_TYPES.includes(file.type),
    );

    if (validFiles.length > 0) {
      onChange([...value, ...validFiles]);
    }

    event.target.value = "";
  };

  const removeFile = (index: number) => {
    onChange(
      value.filter((_, fileIndex) => fileIndex !== index),
    );
  };

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <FileText size={15} />
          Certificates
        </label>

        <span className="optional-badge">
          Optional
        </span>
      </div>

      {value.length > 0 && (
        <div className="certificate-list">
          {value.map((file, index) => (
            <div
              className="certificate-file"
              key={`${file.name}-${index}`}
            >
              {getFileIcon(file)}

              <div className="certificate-info">
                <span>{file.name}</span>

                <small>
                  {file.type === "application/pdf"
                    ? "PDF"
                    : "Image"}
                </small>
              </div>

              <button
                type="button"
                onClick={() => removeFile(index)}
                aria-label={`Remove ${file.name}`}
              >
                <X size={16} />
              </button>
            </div>
          ))}
        </div>
      )}

      <label className="certificate-add">
        <Plus size={18} />

        <span>
          {value.length === 0
            ? "Add certificates"
            : "Add another certificate"}
        </span>

        <small>
          PDF, JPG, JPEG, PNG or WEBP
        </small>

        <input
          type="file"
          accept=".pdf,.jpg,.jpeg,.png,.webp"
          multiple
          onChange={handleFiles}
          hidden
        />
      </label>
    </div>
  );
}
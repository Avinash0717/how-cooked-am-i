"use client";

import { useState } from "react";
import { Video, X } from "lucide-react";

interface IntroductionVideoInputProps {
  value: File | null;
  onChange: (value: File | null) => void;
}

const MAX_DURATION = 120;

export default function IntroductionVideoInput({
  value,
  onChange,
}: IntroductionVideoInputProps) {
  const [error, setError] = useState<string | null>(null);

  const handleVideoChange = (
    event: React.ChangeEvent<HTMLInputElement>,
  ) => {
    const file = event.target.files?.[0];

    if (!file) {
      return;
    }

    setError(null);

    const video = document.createElement("video");

    video.preload = "metadata";

    video.onloadedmetadata = () => {
      URL.revokeObjectURL(video.src);

      if (video.duration > MAX_DURATION) {
        setError("Your introduction video must be under 2 minutes.");
        event.target.value = "";
        return;
      }

      onChange(file);
    };

    video.onerror = () => {
      URL.revokeObjectURL(video.src);
      setError("Could not read this video.");
      event.target.value = "";
    };

    video.src = URL.createObjectURL(file);
  };

  const removeVideo = () => {
    onChange(null);
    setError(null);
  };

  return (
    <div className="field-group">
      <div className="field-heading">
        <label className="field-label">
          <Video size={15} />
          Introduction Video
        </label>

        <span className="optional-badge">
          Optional
        </span>
      </div>

      {!value ? (
        <label className="video-add">
          <Video size={20} />

          <span>Add your introduction video</span>

          <small>
            Maximum duration: 2 minutes
          </small>

          <input
            type="file"
            accept=".mp4,.webm,.mov,video/mp4,video/webm,video/quicktime"
            onChange={handleVideoChange}
            hidden
          />
        </label>
      ) : (
        <div className="video-selected">
          <Video size={18} />

          <div className="video-info">
            <span>{value.name}</span>
            <small>
              {(value.size / (1024 * 1024)).toFixed(2)} MB
            </small>
          </div>

          <button
            type="button"
            onClick={removeVideo}
            aria-label="Remove introduction video"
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
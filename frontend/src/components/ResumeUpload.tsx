import { useState } from "react";
import { uploadResume } from "../lib/api";

export default function ResumeUpload() {
  const [file, setFile] = useState<File | null>(null);
  const [extractedText, setExtractedText] = useState<string>("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>("");

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setError("");
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a file first.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const result = await uploadResume(file);
      setExtractedText(result.extracted_text);
    } catch (err) {
      setError("Something went wrong uploading your resume.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl w-full bg-white rounded-lg shadow p-6">
      <h2 className="text-lg font-semibold text-gray-800 mb-4">
        Upload Your Resume
      </h2>

      <input
        type="file"
        accept=".pdf,.docx"
        onChange={handleFileChange}
        className="block mb-4 text-sm text-gray-600"
      />

      <button
        onClick={handleUpload}
        disabled={loading}
        className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 disabled:bg-gray-400"
      >
        {loading ? "Uploading..." : "Upload Resume"}
      </button>

      {error && <p className="text-red-600 mt-3 text-sm">{error}</p>}

      {extractedText && (
        <div className="mt-6">
          <h3 className="font-medium text-gray-700 mb-2">Extracted Text:</h3>
          <pre className="bg-gray-100 p-3 rounded text-xs max-h-60 overflow-y-auto whitespace-pre-wrap">
            {extractedText}
          </pre>
        </div>
      )}
    </div>
  );
}

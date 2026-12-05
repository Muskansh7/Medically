
import { useState } from "react";
import {
  ImagePlus,
  UploadCloud,
  FileImage,
  X,
  Sparkles
} from "lucide-react";

import { analyzeImage } from "../services/api.js";

export default function ImageAnalysis() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState(
    "Please describe this image for educational purposes."
  );
  const [preview, setPreview] = useState("");
  const [result, setResult] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function choose(f) {
    if (!f) return;

    if (!f.type.startsWith("image/")) {
      setError("Please select an image file.");
      return;
    }

    setFile(f);
    setPreview(URL.createObjectURL(f));
    setResult("");
    setError("");
  }

  async function submit(e) {
    e.preventDefault();

    if (!file) return;

    setLoading(true);
    setError("");

    try {
      const data = await analyzeImage(file, question);

      setResult(
        data.answer ||
        data.response ||
        data.final_answer ||
        JSON.stringify(data, null, 2)
      );
    } catch (err) {
      setError(
        `Image analysis could not connect: ${err.message}. Confirm that your FastAPI backend implements the configured image endpoint.`
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="utility-page">
      <div className="page-intro">
        <div className="eyebrow">
          <ImagePlus size={15} />
          MULTIMODAL ANALYSIS
        </div>

        <h1>Medical image analysis</h1>

        <p>
          Upload an image and submit it to your configured medical vision
          service.
        </p>
      </div>

      <form className="analysis-card" onSubmit={submit}>
        <label className="upload-zone">
          {preview ? (
            <img src={preview} alt="Selected preview" />
          ) : (
            <>
              <UploadCloud size={34} />
              <b>Choose an image to analyse</b>
              <span>PNG, JPG or WEBP</span>
            </>
          )}

          <input
            type="file"
            accept="image/*"
            onChange={e => choose(e.target.files?.[0])}
          />
        </label>

        {file && (
          <div className="file-line">
            <FileImage size={16} />
            {file.name}

            <button
              type="button"
              onClick={() => {
                setFile(null);
                setPreview("");
              }}
            >
              <X size={15} />
            </button>
          </div>
        )}

        <label className="field-label" htmlFor="image-question">
          What would you like to know?
        </label>

        <textarea
          id="image-question"
          value={question}
          onChange={e => setQuestion(e.target.value)}
          rows={3}
        />

        <button
          className="primary-button"
          disabled={!file || loading}
        >
          {loading ? (
            "Analysing…"
          ) : (
            <>
              <Sparkles size={16} />
              Analyse image
            </>
          )}
        </button>

        {error && (
          <div className="notice error-notice">{error}</div>
        )}

        {result && (
          <div className="analysis-result">
            <h3>Analysis result</h3>
            <p>{result}</p>
          </div>
        )}
      </form>

      <p className="disclaimer">
        Do not use AI image analysis as a diagnosis. Avoid uploading
        identifying personal information.
      </p>
    </div>
  );
}

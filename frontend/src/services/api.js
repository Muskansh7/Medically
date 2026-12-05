
const API_URL =
  import.meta.env.VITE_API_URL || "http://localhost:8000";

export const WS_URL =
  import.meta.env.VITE_WS_URL || "ws://localhost:8000/ws/chat";

const IMAGE_ENDPOINT =
  import.meta.env.VITE_IMAGE_ENDPOINT || "/api/analyze-image";

export async function analyzeImage(
  file,
  question = "Please describe this medical image for educational purposes."
) {
  const body = new FormData();

  body.append("file", file);
  body.append("question", question);

  const response = await fetch(
    `${API_URL}${IMAGE_ENDPOINT}`,
    {
      method: "POST",
      body
    }
  );

  if (!response.ok) {
    const detail = await response.text();

    throw new Error(
      detail || `Image analysis failed (${response.status}).`
    );
  }

  return response.json();
}

export async function checkHealth() {
  try {
    const response = await fetch(`${API_URL}/health`);
    return response.ok;
  } catch {
    return false;
  }
}

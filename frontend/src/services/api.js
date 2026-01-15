const BASE_URL = import.meta.env.VITE_API_URL;

// src/services/api.js
export async function sendDrawingForGuess(image, target) {
  const response = await fetch("http://localhost:8000/guess", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      image,
      target, // ✅ REQUIRED
    }),
  });

  return response.json();
}



export async function uploadImageForGuess(file) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${BASE_URL}/guess`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("Failed to upload image for guess");
  }

  return response.json();
}

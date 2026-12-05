import os

from dotenv import load_dotenv
from PIL import Image
from google import genai


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def run_vision_agent(image_path: str) -> str:
    """
    Analyze a medical image using Gemini Vision.
    """

    if not image_path:
        return "No image was provided."

    if not os.path.exists(image_path):
        return "The specified image could not be found."

    image = Image.open(image_path)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[
            """
You are a medical image analysis assistant.

Analyze the provided image carefully.

Structure your response as:

### Observable Findings
Describe only what can reasonably be observed.

### Possible Interpretations
Mention possible abnormalities or conditions as possibilities,
not as confirmed diagnoses.

### Uncertainty
Explain what cannot be determined reliably from the image alone.

### Recommended Next Step
Explain when professional medical evaluation would be appropriate.

Important:
- Do not provide a definitive diagnosis.
- Do not claim certainty.
- Do not invent findings that are not visible.
- Do not provide personalized treatment or medication instructions.
""",
            image
        ]
    )

    return response.text
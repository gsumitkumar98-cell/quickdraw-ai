import base64
import io
import os
import time
import json
import logging
from PIL import Image
from dotenv import load_dotenv
from google import genai

# -------------------------------------------------
# Setup
# -------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("quickdraw-ai")

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

# must match frontend
WORDS = [
    "circle","square","triangle","star","heart",
    "sun","moon","cloud","tree","leaf","flower",
    "house","cup","clock","key","umbrella",
    "fish","bird","duck","cat","dog","apple","banana"
]

# -------------------------------------------------
# CORE LOGIC (VALIDATION, NOT GUESSING)
# -------------------------------------------------

def validate_drawing(image_bytes: bytes, target: str) -> dict:
    prompt = f"""
You are judging a QuickDraw-style drawing game.

The image is a SIMPLE hand-drawn black-line sketch on a white background.
The drawing may be messy, uneven, open-ended, or slightly overlapping.

TASK:
Decide whether the drawing represents the object below.

TARGET OBJECT:
"{target}"

HOW TO JUDGE (IMPORTANT):
- Judge the OVERALL SHAPE, not drawing quality.
- Small gaps, overlaps, or uneven lines are OK.
- The drawing does NOT need to be closed or symmetrical.
- Assume the drawer is human and imperfect.

ACCEPT IF:
- The drawing has the BASIC SHAPE of the target.
- The main visual idea is clear at a glance.

REJECT IF:
- The drawing looks like a DIFFERENT object.
- The drawing is just a random line or gesture.
- The shape does not match the target’s basic form.

VERY IMPORTANT:
- Do NOT be overly strict.
- Do NOT imagine missing parts.
- Decide only from what is visible.

OUTPUT:
Respond ONLY with valid JSON.
No explanation.

JSON:
{{"correct": true}}
""".strip()




    # ---------- Load image ----------
    try:
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception as e:
        logger.error("Invalid image: %s", e)
        return _result(target, False, 0)

    start = time.time()

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[image, prompt],
            config={
                "temperature": 0.0,
                "response_mime_type": "application/json",
            },
        )

        latency = round(time.time() - start, 2)

        raw = response.candidates[0].content.parts[0].text
        logger.info("Gemini raw: %s", raw)

        result = json.loads(raw)

        # HARD BOOLEAN NORMALIZATION
        correct = result.get("correct") is True

        return _result(target, correct, latency)

    except Exception as e:
        logger.error("Gemini error: %s", e)
        return _result(target, False, 0)


# -------------------------------------------------
# Helpers
# -------------------------------------------------

def guess_image_base64(b64_string: str, target: str) -> dict:
    try:
        raw_bytes = base64.b64decode(b64_string.split(",", 1)[1])
    except:
        return _result(target, False, 0)

    return validate_drawing(raw_bytes, target)

def _result(target, correct, time_taken):
    return {
        "target": target,
        "guess": target if correct else "",
        "confidence": 1.0 if correct else 0.0,
        "correct": correct,
        "time_taken": time_taken,
    }


# import base64
# import io
# import os
# import time
# import json
# import logging
# from PIL import Image
# from dotenv import load_dotenv
# from google import genai

# from ai.word_generator import generate_wordlist
# from ai.evaluator import match_guess

# # -------------------------------------------------
# # Setup
# # -------------------------------------------------

# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger("quickdraw-ai")

# load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# if not GEMINI_API_KEY:
#     raise RuntimeError("GEMINI_API_KEY not found")

# client = genai.Client(api_key=GEMINI_API_KEY)

# WORDS = generate_wordlist(temperature=0.7)
# MIN_CONFIDENCE = 0.45 
# # -------------------------------------------------
# # Core Gemini logic
# # -------------------------------------------------
# def guess_from_gemini(image_bytes: bytes, max_retries=1) -> dict:
    # prompt = (
    #      "You are recognizing a QuickDraw-style sketch.\n"
    # "The drawing is simple black strokes on white.\n\n"

    # "Task:\n"
    # "- Pick the MOST LIKELY object from the list.\n"
    # "- If the drawing reasonably matches an object, guess it.\n"
    # "- If it does not match anything, return empty string.\n\n"

    # "IMPORTANT:\n"
    # "- Empty guess MUST be \"\" (not empty, none, unknown).\n\n"

    # "Return JSON ONLY:\n"
    # "{\"guess\": \"\", \"confidence\": 0.0}\n\n"

    # f"Allowed words: {WORDS}"
    # )

#     # ---------- Load image ----------
#     try:
#         image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
#     except Exception as e:
#         logger.error("Invalid image: %s", e)
#         return _empty_result()

#     for attempt in range(1, max_retries + 2):
#         try:
#             start = time.time()

#             response = client.models.generate_content(
#                 model="gemini-2.0-flash",
#                 contents=[image, prompt],
#                 config={
#                     "temperature": 0.2,
#                     "response_mime_type": "application/json",
#                 },
#             )
        
#             latency = round(time.time() - start, 2)

#             raw = response.candidates[0].content.parts[0].text
#             logger.info("Gemini raw response: %s", raw)

#             result = json.loads(raw)

#             guess = result.get("guess", "").strip().lower()
#             confidence = float(result.get("confidence", 0))
#             confidence = max(0.0, min(confidence, 1.0))

#             # ---------- HARD SAFETY GUARD ----------
#             if guess in {"empty", "none", "null", "unknown"}:
#                 guess = ""

#             # ---------- CONFIDENCE GATE ----------
#             if not guess or confidence < MIN_CONFIDENCE:
#                 return {
#                     "guess": "",
#                     "confidence": confidence,
#                     "time_taken": latency,
#                     "correct": False,
#                     "attempt": attempt,
#                 }

#             correct = match_guess(guess, WORDS)

#             return {
#                 "guess": guess,
#                 "confidence": confidence,
#                 "time_taken": latency,
#                 "correct": correct,
#                 "attempt": attempt,
#             }

#         except Exception as e:
#             logger.warning("Gemini attempt %s failed: %s", attempt, e)
#             time.sleep(0.5)

#     return _empty_result()
# # -------------------------------------------------
# # Public helpers
# # -------------------------------------------------
# def _empty_result():
#     return {
#         "guess": "",
#         "confidence": 0,
#         "time_taken": 0,
#         "correct": False,
#     }

# def guess_image_base64(b64_string: str) -> dict:
#     try:
#         raw_bytes = base64.b64decode(b64_string.split(",", 1)[1])
#     except Exception:
#         return {"error": "Invalid Base64 image"}

#     return guess_from_gemini(raw_bytes)


# def guess_image_file(image_bytes: bytes) -> dict:
#     return guess_from_gemini(image_bytes)

# # import base64
# # import io
# # import os
# # import time
# # import json
# # import logging
# # from PIL import Image
# # from dotenv import load_dotenv
# # from google import genai

# # from ai.word_generator import generate_wordlist
# # from ai.evaluator import match_guess

# # logging.basicConfig(level=logging.INFO)
# # logger = logging.getLogger("quickdraw-ai")

# # # Load env
# # load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

# # GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# # if not GEMINI_API_KEY:
# #     raise RuntimeError("GEMINI_API_KEY not found")

# # client = genai.Client(api_key=GEMINI_API_KEY)

# # WORDS = generate_wordlist(temperature=0.7)

# # # -------------------------------------------------

# # def guess_from_gemini(image_bytes: bytes, max_retries=2) -> dict:
# #     prompt = (
# #         "Return ONLY valid JSON.\n"
# #         "Schema:\n"
# #         "{\"guess\": \"<word>\", \"confidence\": 0.0}\n\n"
# #         f"Allowed words: {WORDS}\n"
# #         "If unsure return {\"guess\":\"\",\"confidence\":0}"
# #     )

# #     try:
# #         image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
# #     except Exception as e:
# #         logger.error(f"Image load failed: {e}")
# #         return {"guess": "", "confidence": 0, "time_taken": 0, "correct": False}

# #     for attempt in range(1, max_retries + 2):
# #         try:
# #             start = time.time()

# #             response = client.models.generate_content(
# #                 model="gemini-2.0-flash",
# #                 contents=[
# #                     image,
# #                     prompt
# #                 ],
# #                 config={
# #                     "temperature": 0.2,
# #                     "response_mime_type": "application/json",
# #                 }
# #             )

# #             latency = round(time.time() - start, 2)

# #             raw = response.candidates[0].content.parts[0].text
# #             logger.info(f"Gemini raw response: {raw}")

# #             result = json.loads(raw)

# #             guess = result.get("guess", "").lower().strip()
# #             confidence = float(result.get("confidence", 0))
# #             confidence = max(0.0, min(confidence, 1.0))

# #             correct = match_guess(guess, WORDS)

# #             return {
# #                 "guess": guess,
# #                 "confidence": confidence,
# #                 "time_taken": latency,
# #                 "correct": correct,
# #                 "attempt": attempt,
# #             }

# #         except Exception as e:
# #             logger.warning(f"Gemini attempt {attempt} failed: {e}")
# #             time.sleep(0.5)

# #     return {
# #         "guess": "",
# #         "confidence": 0,
# #         "time_taken": 0,
# #         "correct": False,
# #         "attempt": max_retries + 1,
# #     }

# # # -------------------------------------------------

# # def guess_image_base64(b64_string: str) -> dict:
# #     try:
# #         raw_bytes = base64.b64decode(b64_string.split(",", 1)[1])
# #     except Exception:
# #         return {"error": "Invalid Base64 image"}

# #     return guess_from_gemini(raw_bytes)


# # def guess_image_file(image_bytes: bytes) -> dict:
# #     return guess_from_gemini(image_bytes)

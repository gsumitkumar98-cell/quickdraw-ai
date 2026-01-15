from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from ai.service import guess_image_base64

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/guess")
async def guess(request: Request):
    data = await request.json()
    image = data.get("image")
    target = data.get("target")

    if not image or not target:
        return {"error": "Missing image or target"}

    return guess_image_base64(image, target)



# from fastapi import FastAPI, File, UploadFile, Request
# from fastapi.middleware.cors import CORSMiddleware
# from ai.service import guess_image_base64, guess_image_file, WORDS
# import logging

# app = FastAPI()

# #  Allow any origin (dev mode)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=False,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# logger = logging.getLogger("api")

# @app.get("/")
# def health():
#     return {"status": "ok"}

# @app.get("/words")
# def get_words():
#     return {"words": WORDS}

# @app.post("/guess")
# async def guess(
#     request: Request,
#     file: UploadFile = File(None),
# ):
#     content_type = request.headers.get("content-type", "")

#     # Case 1: Base64 JSON from canvas
#     if "application/json" in content_type:
#         data = await request.json()
#         image = data.get("image")
#         if image:
#             return guess_image_base64(image)

#     # Case 2: multipart/form-data file upload
#     if file:
#         img_bytes = await file.read()
#         return guess_image_file(img_bytes)

#     return {"error": "No image sent"}

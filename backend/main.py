from typing import Union
from model import PneumoniaClassifier
from pydantic import BaseModel        # validation to data
import base64
import io
from PIL import Image       # pillow image 
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

origins = [
    "http://localhost:5173",
]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

class ImageData(BaseModel):
    image_base64: str

classifier = PneumoniaClassifier()
@app.post("/")
def upload_base64(data: ImageData):
    # Decode Base64 → bytes
    image_bytes = base64.b64decode(data.image_base64)

    # Convert bytes → PIL Image        as cv 
    pil_image = Image.open(io.BytesIO(image_bytes))
    prediction = classifier.predict(pil_image)
    print(prediction) # (not pneumonia, 0.20)

    confidence = prediction[1] if prediction[0] == "PNEUMONIA" else 1-prediction[1]
    return {"diagnosis": prediction[0], "confidence": confidence}


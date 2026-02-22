from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Header
from fastapi.responses import JSONResponse
import os
import uuid
from src.services.ai_service import ai_service
from src.services.db_service import db_service
from src.core.config import settings

router = APIRouter(prefix="/api", tags=["chat"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != settings.X_API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")

@router.post("/analyze/{user_id}")
async def analyze_image(
    user_id: str,
    image: UploadFile = File(...)
):
    try:
        # Save uploaded image
        file_ext = os.path.splitext(image.filename)[1]
        file_name = f"{uuid.uuid4()}{file_ext}"
        file_path = os.path.join(UPLOAD_DIR, file_name)
        
        with open(file_path, "wb") as f:
            content = await image.read()
            f.write(content)
        
        # Analyze with Gemini
        response = ai_service.analyze_image(file_path, "Solve this math problem step by step")
        
        # Save to MongoDB
        db_service.save_chat(
            user_id=user_id,
            message="Image analysis request",
            response=response,
            image_name=file_name
        )
        
        return JSONResponse({
            "user_id": user_id,
            "response": response,
            "image_name": file_name
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{user_id}")
async def get_history(user_id: str):
    try:
        history = db_service.get_user_history(user_id)
        return JSONResponse({
            "user_id": user_id,
            "history": [
                {
                    "message": h["message"],
                    "response": h["response"],
                    "image_name": h.get("image_name"),
                    "timestamp": h["timestamp"].isoformat()
                }
                for h in history
            ]
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health():
    return {"status": "ok"}

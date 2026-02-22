# AI Teaching Assistant

Simple AI-powered teaching assistant that analyzes images (especially math problems) using Gemini Vision and stores chat history in MongoDB.

## Features

- **Image Upload**: Upload math problems or any educational images
- **Gemini Vision**: Step-by-step analysis using Google's Gemini 2.0 Flash
- **MongoDB Storage**: All chats stored with unique user IDs
- **Chat History**: Retrieve past conversations by user_id

## Tech Stack

- **Backend**: FastAPI
- **AI Model**: Google Gemini 2.0 Flash (Vision)
- **Database**: MongoDB Atlas
- **Image Processing**: Pillow

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure `.env` file (already created)

3. Run the application:
```bash
python main.py
```

Server runs on `http://localhost:8000`

## API Endpoints

### 1. Analyze Image
**POST** `/api/analyze`

Form Data:
- `user_id`: Unique user identifier
- `image`: Image file (PNG, JPG, etc.)
- `question`: Optional question about the image

Response:
```json
{
  "user_id": "user123",
  "response": "Step-by-step solution...",
  "image_name": "uuid.png"
}
```

### 2. Get Chat History
**GET** `/api/history/{user_id}`

Response:
```json
{
  "user_id": "user123",
  "history": [
    {
      "message": "Solve this problem",
      "response": "Step 1: ...",
      "image_name": "uuid.png",
      "timestamp": "2024-01-01T12:00:00"
    }
  ]
}
```

### 3. Health Check
**GET** `/api/health`

## Example Usage

```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -F "user_id=user123" \
  -F "image=@math.png" \
  -F "question=Solve this step by step"
```

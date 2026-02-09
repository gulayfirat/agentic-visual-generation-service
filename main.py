import logging

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid
import uvicorn
app = FastAPI()
load_dotenv()
from graph.graph import app as agent_app

class VisualRequest(BaseModel):
    id: Optional[str] = None
    imageDescription: str
    isAddText: bool = False
    text: Optional[str] = None
    postType: Optional[str] = None
    postMood: Optional[str] = None
    colorTone: Optional[str] = None
    textStyle: Optional[str] = None


class VisualResponse(BaseModel):
    id: str
    visualUrls: List[str]
    createdAt: datetime


@app.post("/generate", response_model=VisualResponse)
async def generate_api(request: VisualRequest):
    print("Request:\n", request)
    result = await agent_app.ainvoke({"raw_request": request.dict()})
    return VisualResponse(
        id=request.id or str(uuid.uuid4()),
        visualUrls=result["visual_urls"],
        createdAt=datetime.now()
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
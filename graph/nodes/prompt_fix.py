import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from graph.state import ImageGraphState
import  logging

load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

def refine_prompt(state: ImageGraphState):
    req = state["raw_request"]
    base_info = f"Image description: {req.get('imageDescription')}"
    style_info = f"Style: {req.get('postType')}, Mood: {req.get('postMood')}, Color: {req.get('colorTone')}"
    text_info = f"Text to be added to the image: {req.get('text')}" if req.get('isAddText') else ""

    system_msg = (
        f"You are a DALL-E prompt expert. Use this information to create a high-quality visual prompt:: "
        f"{base_info}. {style_info}. {text_info}. Only return the prompt text."
    )
    logging.info("system_msg:\n", system_msg)
    print("system_msg:\n", system_msg)
    response = llm.invoke(system_msg)
    return {"refined_prompt": response.content}
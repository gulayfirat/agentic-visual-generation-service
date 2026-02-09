from typing import List, TypedDict

class ImageGraphState(TypedDict):
    raw_request: dict
    refined_prompt: str
    visual_urls: List[str]
import asyncio
from openai import AsyncOpenAI
from graph.state import ImageGraphState
client = AsyncOpenAI()

async def generate_images(state: ImageGraphState):
    prompt = state["refined_prompt"]
    async def create_one():
        print("Generating images from prompt:\n", prompt)
        res = await client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            n=1,
            size="1024x1024"
        )

        return res.data[0].url

    urls = await asyncio.gather(create_one(), create_one(), create_one(), create_one())
    return {"visual_urls": list(urls)}
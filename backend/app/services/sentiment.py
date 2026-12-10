from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from typing import Literal
from core.config import GEMINI_MODEL, GEMINI_API_KEY


llm = ChatGoogleGenerativeAI(
    model = GEMINI_MODEL,
    google_api_key = GEMINI_API_KEY,
    temperature = 0
)


class Sentiment(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]


structured_llm = llm.with_structured_output(Sentiment)


def analyze_sentiment(review: str):

    prompt = f"""
    This is a review given to a sports player on an online gathering platform.
    Review it and classify its sentiment.

    Review: {review}
    """

    response = structured_llm.invoke(prompt)

    return response.sentiment
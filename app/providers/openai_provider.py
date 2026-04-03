from langchain_openai import ChatOpenAI
from app.providers.base import BaseLLMProvider
from app.core.config import OPENAI_API_KEY, DEFAULT_MODEL

class OpenAIProvider(BaseLLMProvider):
    def __init__(self, model: str | None = None):
        self.model = model or DEFAULT_MODEL
        self.llm = ChatOpenAI(
            model=self.model,
            api_key=OPENAI_API_KEY,
            temperature=0
        )

    def chat(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)
        return response.content
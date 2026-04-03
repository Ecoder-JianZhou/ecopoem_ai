from app.providers.base import BaseLLMProvider

class DeepSeekProvider(BaseLLMProvider):
    def __init__(self, model: str = "deepseek-chat"):
        self.model = model

    def chat(self, prompt: str) -> str:
        raise NotImplementedError("DeepSeek provider will be added next.")
from abc import ABC, abstractmethod


class BaseProvider(ABC):
    def __init__(self, name: str, model: str, api_key: str, cost_per_1k_tokens: float, timeout: int):
        self.name = name
        self.model = model
        self.api_key = api_key
        self.cost_per_1k_tokens = cost_per_1k_tokens
        self.cost_per_1k = cost_per_1k_tokens
        self.timeout = timeout

    @abstractmethod
    async def generate(self, prompt: str) -> tuple[str, int | None]:
        """Generate a response. Returns (text, token_count). token_count may be None."""
        pass

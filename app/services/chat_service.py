from app.providers.base_provider import LLMProvider
from app.providers.gemini_provider import GeminiProvider
from app.providers.openai_provider import OpenAIProvider
from app.schemas.chat import ProviderType


class ChatService:

    def __init__(self):
        self.providers: dict[ProviderType, LLMProvider] = {
            ProviderType.OPENAI: OpenAIProvider(),
            ProviderType.GEMINI: GeminiProvider(),
        }

    def chat(
        self,
        provider: ProviderType,
        prompt: str,
    ) -> str:

        selected_provider = self.providers.get(provider)

        if selected_provider is None:
            raise ValueError(
                f"Unsupported provider: {provider}"
            )

        return selected_provider.generate_response(prompt)
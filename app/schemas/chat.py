from enum import Enum

from pydantic import BaseModel, Field


class ProviderType(str, Enum):
    OPENAI = "openai"
    GEMINI = "gemini"


class ChatRequest(BaseModel):
    provider: ProviderType = Field(
        ...,
        description="LLM provider to use",
    )

    prompt: str = Field(
        ...,
        min_length=1,
        description="User prompt sent to the LLM",
    )


class ChatResponse(BaseModel):
    provider: ProviderType
    response: str
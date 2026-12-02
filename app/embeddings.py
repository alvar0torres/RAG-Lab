from enum import Enum

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

client = AsyncOpenAI()
EMBEDDING_DIMENSIONS = 1536


class EmbeddingModel(str, Enum):
    SMALL = "text-embedding-3-small"
    LARGE = "text-embedding-3-large"


async def create_embeddings(
    texts: list[str],
    model: EmbeddingModel = EmbeddingModel.SMALL,
) -> list[list[float]]:
    if not texts:
        return []

    response = await client.embeddings.create(
        model=model,
        dimensions=EMBEDDING_DIMENSIONS,
        input=texts,
    )

    # Match each returned vector to the corresponding input position.
    return [
        item.embedding for item in sorted(response.data, key=lambda item: item.index)
    ]

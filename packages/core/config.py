from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables / .env."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    azure_openai_model: str
    azure_openai_endpoint: str
    azure_openai_api_key: str
    azure_openai_api_version: str

    azure_embedding_name: str
    azure_embeddings_endpoint: str
    azure_embeddings_key: str
    azure_embeddings_api_version: str


settings = Settings()

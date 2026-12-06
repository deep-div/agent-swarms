from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from packages.core.config import settings

llm = AzureOpenAIChatCompletionClient(
    azure_endpoint=settings.azure_openai_endpoint,
    azure_deployment=settings.azure_openai_model,
    api_key=settings.azure_openai_api_key,
    api_version=settings.azure_openai_api_version,
    model=settings.azure_openai_model,
)

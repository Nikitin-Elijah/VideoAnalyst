from openai import OpenAI

from src.config import YANDEX_CLOUD_FOLDER, YANDEX_CLOUD_MODEL, YANDEX_CLOUD_API_KEY, INSTRUCTIONS
from loguru import logger


class YandexAIClient:
    def __init__(self, cloud_folder: str, cloud_model: str, api_key: str, instructions: str):
        self.cloud_folder = cloud_folder
        self.cloud_model = cloud_model
        self.api_key = api_key
        self.instructions = instructions
        self.client = OpenAI(
            api_key=self.api_key,
            project=self.cloud_folder,
            base_url="https://rest-assistant.api.cloud.yandex.net/v1",
        )

    def get_response(self, request: str) -> str:
        try:
            response = self.client.responses.create(
                model=f"gpt://{self.cloud_folder}/{self.cloud_model}",
                input=[{"role": "user", "content": request}],
                instructions=self.instructions,
            )
            return response.output_text
        except Exception as e:
            logger.error(e)


if __name__ == "__main__":
    ai_client = YandexAIClient(
        cloud_folder=YANDEX_CLOUD_FOLDER,
        cloud_model=YANDEX_CLOUD_MODEL,
        api_key=YANDEX_CLOUD_API_KEY,
        instructions=INSTRUCTIONS
    )
    request = input()
    print(ai_client.get_response(request=request))

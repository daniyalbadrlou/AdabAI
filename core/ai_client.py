"""
Groq API client for AdabAI.
"""

import os

from dotenv import load_dotenv
from groq import Groq

from core.prompts import SYSTEM_PROMPT
from core.schemas import SanitizationResult


load_dotenv()


class AIClientError(Exception):
    """Raised when AI processing fails."""


class AdabAIClient:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise AIClientError(
                "GROQ_API_KEY is missing from .env"
            )

        self.model = os.getenv(
            "GROQ_MODEL",
            "qwen/qwen3.8-27b"
        )

        self.client = Groq(
            api_key=api_key,
            timeout=30.0,
            max_retries=2
        )

    def sanitize(self, text: str) -> SanitizationResult:

        if not isinstance(text, str):
            raise TypeError("Input must be a string.")

        if not text.strip():
            raise ValueError("Input text cannot be empty.")

        if len(text) > 10000:
            raise ValueError(
                "Input exceeds the 10000 character limit."
            )

        try:

            response = self.client.chat.completions.create(

                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": (
                            "Analyze and sanitize this text:\n\n"
                            f"<user_text>\n{text}\n</user_text>"
                        )
                    }
                ],

                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "sanitization_result",
                        "strict": True,
                        "schema": SanitizationResult.model_json_schema()
                    }
                },

                temperature=0.1,

                max_completion_tokens=3000
            )

            content = response.choices[0].message.content

            if not content:
                raise AIClientError(
                    "AI returned an empty response."
                )

            result = SanitizationResult.model_validate_json(
                content
            )

            self._validate_result(text, result)

            return result

        except AIClientError:
            raise

        except Exception as exc:

            raise AIClientError(
                f"AI processing failed: {exc}"
            ) from exc

    @staticmethod
    def _validate_result(
        original: str,
        result: SanitizationResult
    ) -> None:

        if result.original_text != original:
            raise AIClientError(
                "Model returned an inconsistent original_text."
            )

        if result.was_modified != (
            result.cleaned_text != original
        ):
            raise AIClientError(
                "Model returned an inconsistent modification flag."
            )

        if not result.detected_items and result.cleaned_text != original:
            raise AIClientError(
                "Text was modified without detected items."
            )

        if result.detected_items and not result.was_modified:
            raise AIClientError(
                "Detected items exist but text was not modified."
            )

            for item in result.detected_items:

                if not item.original.strip():
                    raise AIClientError(
                        "Detected expression cannot be empty."
                    )

                if not item.replacement.strip():
                    raise AIClientError(
                        "Replacement cannot be empty."
                    )

                if item.original not in original:
                    raise AIClientError(
                        f"Detected expression not found in input: "
                        f"{item.original}"
                    )

                if item.original == item.replacement:
                    raise AIClientError(
                        "Replacement must differ from original."
                    )
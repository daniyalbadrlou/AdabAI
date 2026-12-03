from core.normalizer import normalize_text
from core.ai_client import AdabAIClient, AIClientError
from core.schemas import SanitizationResult


class AnalyzerError(Exception):
    pass


class AdabAIAnalyzer:

    def __init__(self):
        self.ai_client = AdabAIClient()

    def analyze(self, text: str) -> SanitizationResult:

        if not isinstance(text, str):
            raise AnalyzerError("Input must be a string.")

        if not text.strip():
            raise AnalyzerError("Input cannot be empty.")

        normalized_text = normalize_text(text)

        try:
            result = self.ai_client.sanitize(normalized_text)

            # Restore the exact user input.
            return result.model_copy(
                update={
                    "original_text": text,
                    "was_modified": result.cleaned_text != text
                }
            )

        except AIClientError as error:
            raise AnalyzerError(
                f"AI analysis failed: {error}"
            ) from error
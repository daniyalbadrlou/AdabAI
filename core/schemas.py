"""
Pydantic response schemas for AdabAI.
"""

from pydantic import BaseModel, Field, ConfigDict


class DetectedItem(BaseModel):

    model_config = ConfigDict(extra="forbid")

    original: str = Field(
        description="Original offensive expression."
    )

    replacement: str = Field(
        description="Contextually appropriate replacement."
    )

    category: str = Field(
        description="Category of the offensive expression."
    )

    reason: str = Field(
        description="Brief explanation of the detection."
    )


class SanitizationResult(BaseModel):

    model_config = ConfigDict(extra="forbid")

    original_text: str

    cleaned_text: str

    detected_items: list[DetectedItem]

    was_modified: bool
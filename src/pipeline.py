from typing import Any, Dict

try:
    from .information_extractor import extract_information
    from .intent_classifier import predict_intent
    from .message_generator import (
        MessageGenerationError,
        generate_professional_message,
    )
    from .normalization import normalize_text
except ImportError:
    from information_extractor import extract_information
    from intent_classifier import predict_intent
    from message_generator import MessageGenerationError, generate_professional_message
    from normalization import normalize_text


PipelineResult = Dict[str, Any]


def process_message(message: str) -> PipelineResult:
    """Run normalization, classification, extraction, and message generation."""
    if not isinstance(message, str):
        raise TypeError("message must be a string.")
    if not message.strip():
        raise ValueError("message must not be empty.")

    normalized_message = normalize_text(message)
    predicted_intent, confidence = predict_intent(normalized_message)
    extracted_information = extract_information(normalized_message)

    result = {
        "original_message": message,
        "normalized_message": normalized_message,
        "predicted_intent": predicted_intent,
        "confidence": confidence,
        "extracted_information": extracted_information,
        "generated_message": None,
        "review_required": True,
        "generation_error": None,
    }

    try:
        result["generated_message"] = generate_professional_message(
            message,
            normalized_message,
            predicted_intent,
            extracted_information,
        )
    except (MessageGenerationError, ValueError) as error:
        result["generation_error"] = str(error)

    return result

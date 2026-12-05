from src.intent_classifier import load_dataset, normalize_text, predict_intent


TEST_MESSAGES = [
    (
        "Sir, the portal rejected my report file near the deadline. "
        "May I send it tomorrow instead?",
        "assignment_extension",
    ),
    (
        "Ma'am, I need one more day to finish my lab report. Could I submit it Friday?",
        "assignment_extension",
    ),
    (
        "Sir, I was in the morning lecture, but the card scanner did not record me. "
        "Could you check my attendance?",
        "attendance_request",
    ),
    (
        "My attendance percentage is below the requirement. What steps can I take "
        "to resolve the shortage?",
        "attendance_request",
    ),
    (
        "Could you explain why the inner derivative is multiplied when applying "
        "the chain rule?",
        "academic_clarification",
    ),
    (
        "Ma'am, for the practical submission, do we need a written report or a live "
        "demonstration of the program?",
        "academic_clarification",
    ),
    (
        "Understood, Sir. I will review the slides before Thursday's class.",
        "academic_reply",
    ),
    (
        "Thanks, Ma'am. I understand the revised lab instructions and will "
        "follow them.",
        "academic_reply",
    ),
]


def main() -> None:
    print("WRITEMATE EDU - INTENT CLASSIFIER EXAMPLES")
    print("-" * 72)

    training_texts, _ = load_dataset()
    training_texts = {text.casefold() for text in training_texts}

    for index, (message, expected_intent) in enumerate(TEST_MESSAGES, start=1):
        normalized_message = normalize_text(message)
        if normalized_message.casefold() in training_texts:
            raise AssertionError(
                "Example {} is copied directly from the training dataset.".format(
                    index
                )
            )
        predicted_intent, confidence = predict_intent(message)

        print("\nExample {}".format(index))
        print("Original message:   {}".format(message))
        print("Normalized message: {}".format(normalized_message))
        print("Expected intent:    {}".format(expected_intent))
        print("Predicted intent:   {}".format(predicted_intent))
        print("Confidence score:   {:.4f}".format(confidence))

        if predicted_intent != expected_intent:
            raise AssertionError(
                "Example {} expected {} but predicted {}.".format(
                    index, expected_intent, predicted_intent
                )
            )
        if not 0.0 <= confidence <= 1.0:
            raise AssertionError(
                "Example {} returned an invalid confidence score.".format(index)
            )

    try:
        predict_intent("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Empty input should raise ValueError.")

    print("\nAll {} example checks passed.".format(len(TEST_MESSAGES)))


if __name__ == "__main__":
    main()

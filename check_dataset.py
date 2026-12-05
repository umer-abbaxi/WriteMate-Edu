import csv
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path


DATASET_PATH = Path(__file__).parent / "data" / "dataset.csv"
REQUIRED_COLUMNS = [
    "input_text",
    "normalized_text",
    "intent",
    "reason",
    "key_information",
    "reference_message",
    "source_type",
    "review_status",
]
APPROVED_INTENTS = {
    "assignment_extension",
    "attendance_request",
    "academic_clarification",
    "academic_reply",
}
EXPECTED_RECORDS = 300
EXPECTED_PER_INTENT = 75


def main():
    errors = []
    warnings = []

    with DATASET_PATH.open(encoding="utf-8-sig", newline="") as dataset_file:
        reader = csv.DictReader(dataset_file)
        if reader.fieldnames != REQUIRED_COLUMNS:
            errors.append(
                "Columns must appear in this exact order: "
                + ", ".join(REQUIRED_COLUMNS)
            )
        rows = list(reader)

    if len(rows) != EXPECTED_RECORDS:
        errors.append(
            "Expected {} records, found {}.".format(EXPECTED_RECORDS, len(rows))
        )

    intent_counts = Counter(row.get("intent", "") for row in rows)
    for intent in sorted(APPROVED_INTENTS):
        count = intent_counts[intent]
        if count != EXPECTED_PER_INTENT:
            errors.append(
                "Expected {} records for {}, found {}.".format(
                    EXPECTED_PER_INTENT, intent, count
                )
            )

    invalid_intents = sorted(set(intent_counts) - APPROVED_INTENTS)
    if invalid_intents:
        errors.append("Invalid intent labels: {}".format(", ".join(invalid_intents)))

    seen_inputs = set()
    duplicates = []
    normalized_inputs = []
    for row_number, row in enumerate(rows, start=2):
        input_text = (row.get("input_text") or "").strip()
        normalized_text = (row.get("normalized_text") or "").strip()
        reference_message = (row.get("reference_message") or "").strip()

        for field in ("input_text", "normalized_text", "intent"):
            if not (row.get(field) or "").strip():
                errors.append("Row {} has an empty {}.".format(row_number, field))

        if not reference_message:
            errors.append("Row {} has an empty reference_message.".format(row_number))

        input_key = " ".join(input_text.casefold().split())
        if input_key and input_key in seen_inputs:
            duplicates.append(row_number)
        elif input_key:
            seen_inputs.add(input_key)
            normalized_inputs.append((row_number, row.get("intent", ""), input_key))

        if input_text and normalized_text:
            input_words = input_text.split()
            normalized_words = normalized_text.split()
            if len(input_words) < 3 or len(normalized_words) < 3:
                warnings.append(
                    "Row {} is unusually short; review meaning and context.".format(
                        row_number
                    )
                )
            larger = max(len(input_words), len(normalized_words))
            smaller = min(len(input_words), len(normalized_words))
            if larger > 2 * smaller:
                warnings.append(
                    "Row {} changes greatly in length during normalization; "
                    "review for meaning preservation.".format(row_number)
                )

        if reference_message and input_text:
            if reference_message.casefold() == input_text.casefold():
                warnings.append(
                    "Row {} reference is unchanged from the informal input.".format(
                        row_number
                    )
                )
            if any(marker in reference_message for marker in ("[", "]", "{", "}")):
                warnings.append(
                    "Row {} reference may contain an unfilled placeholder.".format(
                        row_number
                    )
                )

    if duplicates:
        errors.append(
            "Duplicate input messages found on CSV rows: {}.".format(
                ", ".join(map(str, duplicates[:20]))
            )
        )

    similar_pairs = []
    for index, (row_number, intent, input_text) in enumerate(normalized_inputs):
        for other_row, other_intent, other_text in normalized_inputs[index + 1 :]:
            if intent == other_intent and SequenceMatcher(
                None, input_text, other_text
            ).ratio() >= 0.92:
                similar_pairs.append((row_number, other_row))

    if similar_pairs:
        examples = ", ".join(
            "rows {} and {}".format(*pair) for pair in similar_pairs[:10]
        )
        warnings.append(
            "{} same-intent input pairs are highly similar; review for "
            "template or spelling-only variants. Examples: {}.".format(
                len(similar_pairs), examples
            )
        )

    print("Dataset:", DATASET_PATH)
    print("Records:", len(rows))
    print("Intent distribution:")
    for intent in sorted(APPROVED_INTENTS):
        print("  {}: {}".format(intent, intent_counts[intent]))
    print("Duplicate input messages:", len(duplicates))
    print("Missing required values:", sum("empty " in error for error in errors))
    print("Consistency/review warnings:", len(warnings))

    for warning in warnings[:30]:
        print("WARNING:", warning)
    if len(warnings) > 30:
        print("WARNING: {} additional warnings omitted.".format(len(warnings) - 30))
    for error in errors:
        print("ERROR:", error)

    if errors:
        raise SystemExit(1)
    print("Validation passed. Warnings are heuristic review flags, not semantic proof.")


if __name__ == "__main__":
    main()

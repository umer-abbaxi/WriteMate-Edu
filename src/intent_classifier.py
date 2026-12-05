import csv
from collections import Counter
from pathlib import Path
from typing import List, Tuple

from joblib import dump, load
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

try:
    from .normalization import normalize_text
except ImportError:
    from normalization import normalize_text


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "dataset.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "intent_classifier.pkl"
INTENT_LABELS = [
    "assignment_extension",
    "attendance_request",
    "academic_clarification",
    "academic_reply",
]


def load_dataset() -> Tuple[List[str], List[str]]:
    """Load only normalized_text and intent from the dataset."""
    try:
        with DATASET_PATH.open(encoding="utf-8-sig", newline="") as dataset_file:
            reader = csv.DictReader(dataset_file)
            required_columns = {"normalized_text", "intent"}
            if reader.fieldnames is None or not required_columns.issubset(
                reader.fieldnames
            ):
                raise ValueError(
                    "Dataset must contain normalized_text and intent columns."
                )
            rows = list(reader)
    except FileNotFoundError as error:
        raise FileNotFoundError(
            "Dataset file not found: {}".format(DATASET_PATH)
        ) from error
    except csv.Error as error:
        raise ValueError(
            "Could not parse dataset CSV: {}".format(error)
        ) from error

    texts = []
    labels = []
    for row_number, row in enumerate(rows, start=2):
        text = (row.get("normalized_text") or "").strip()
        intent = (row.get("intent") or "").strip()
        if not text:
            raise ValueError(
                "Dataset row {} has an empty normalized_text.".format(row_number)
            )
        if not intent:
            raise ValueError(
                "Dataset row {} has an empty intent.".format(row_number)
            )
        if intent not in INTENT_LABELS:
            raise ValueError(
                "Dataset row {} has an unsupported intent: {}.".format(
                    row_number, intent
                )
            )
        texts.append(text)
        labels.append(intent)

    if not texts:
        raise ValueError("Dataset contains no training records.")

    counts = Counter(labels)
    missing_labels = [label for label in INTENT_LABELS if counts[label] == 0]
    if missing_labels:
        raise ValueError(
            "Dataset is missing intent labels: {}.".format(
                ", ".join(missing_labels)
            )
        )
    too_small = [label for label in INTENT_LABELS if counts[label] < 2]
    if too_small:
        raise ValueError(
            "At least two records are required for each intent to stratify the split: "
            "{}.".format(", ".join(too_small))
        )

    return texts, labels


def build_pipeline() -> Pipeline:
    """Create a TF-IDF and Logistic Regression text classifier."""
    return Pipeline(
        [
            (
                "tfidf",
                TfidfVectorizer(
                    analyzer="char_wb",
                    ngram_range=(2, 5),
                    min_df=1,
                    sublinear_tf=True,
                ),
            ),
            (
                "classifier",
                LogisticRegression(max_iter=1000, random_state=42),
            ),
        ]
    )


def train_and_evaluate() -> Pipeline:
    """Train, evaluate, and save the complete text-classification pipeline."""
    texts, labels = load_dataset()
    x_train, x_test, y_train, y_test = train_test_split(
        texts,
        labels,
        test_size=0.2,
        stratify=labels,
        random_state=42,
    )

    pipeline = build_pipeline()
    # Keeping TF-IDF inside the pipeline prevents fitting it on test messages.
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)

    precision, recall, f1_score, _ = precision_recall_fscore_support(
        y_test,
        predictions,
        labels=INTENT_LABELS,
        average="macro",
        zero_division=0,
    )
    accuracy = accuracy_score(y_test, predictions)

    print("Preliminary evaluation on a small synthetic dataset")
    print("Training records: {}".format(len(x_train)))
    print("Testing records: {}".format(len(x_test)))
    print("Accuracy: {:.4f}".format(accuracy))
    print("Macro precision: {:.4f}".format(precision))
    print("Macro recall: {:.4f}".format(recall))
    print("Macro F1-score: {:.4f}".format(f1_score))
    print("\nClassification report:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=INTENT_LABELS,
            target_names=INTENT_LABELS,
            zero_division=0,
        )
    )
    print("Confusion matrix (rows=actual, columns=predicted):")
    print("Label order: {}".format(", ".join(INTENT_LABELS)))
    print(confusion_matrix(y_test, predictions, labels=INTENT_LABELS))

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    dump(pipeline, MODEL_PATH)
    print("\nSaved complete pipeline to: {}".format(MODEL_PATH))
    print(
        "This score is preliminary; the dataset is small and synthetic, "
        "so it does not establish real-world performance."
    )
    return pipeline


def predict_intent(message: str) -> Tuple[str, float]:
    """Normalize a student message and return its intent and confidence."""
    if not isinstance(message, str):
        raise TypeError("message must be a string.")
    if not message.strip():
        raise ValueError("message must not be empty.")
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            "Trained model not found at {}. Train it first with "
            "'python -m src.intent_classifier'.".format(MODEL_PATH)
        )

    normalized_message = normalize_text(message)
    pipeline = load(MODEL_PATH)
    probabilities = pipeline.predict_proba([normalized_message])[0]
    classifier = pipeline.named_steps["classifier"]
    best_index = int(probabilities.argmax())
    predicted_intent = str(classifier.classes_[best_index])
    confidence = float(probabilities[best_index])
    return predicted_intent, confidence


def main() -> None:
    train_and_evaluate()


if __name__ == "__main__":
    main()


from src.normalization import normalize_text

# Test messages
test_messages = [
    "sir aj assignment submit krni hai plz guide kr dein",
    "maam mujhe question smjh nhi aya",
    "sir ap assignment ki deadline extend kr dein",
    "plz lecture notes share kr dein",
    "sir meri attendance short hai"
]

print("WRITEMATE EDU - NORMALIZATION TEST")
print("-" * 60)

for message in test_messages:
    result = normalize_text(message)

    print("\nOriginal:   ", message)
    print("Normalized: ", result)

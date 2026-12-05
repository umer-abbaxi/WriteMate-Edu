
import re

# Common Roman Urdu spelling variations

NORMALIZATION_DICT = {
    # Common verbs
    "kr": "kar",
    "krna": "karna",
    "krny": "karne",
    "krne": "karne",
    "krta": "karta",
    "krti": "karti",
    "krty": "karte",
    "krdein": "kar dein",
    "krdo": "kar do",
    "krni": "karni",

    # Common spelling variations
    "nhi": "nahi",
    "nai": "nahi",
    "aj": "aaj",
    "smjh": "samajh",
    "aya": "aaya",
    "agya": "aa gaya",
    "ap": "aap",
    "apki": "aapki",
    "apka": "aapka",
    "plz": "please",
    "pls": "please",
    "bta": "bata",
    "btaen": "batayein",
    "dy": "de",
    "hy": "hai",
    "hn": "haan",
    "han": "haan",
    "mjy": "mujhe",
    "mjhy": "mujhe",
    "chahye": "chahiye",
    "chahie": "chahiye",

    # Academic communication
    "maam": "Ma'am",
    "mam": "Ma'am",
    "sir": "Sir",
    "uni": "university",
    "asg": "assignment"
}



def normalize_text(text):

    # Convert input to lowercase for dictionary matching
    words = text.split()

    normalized_words = []

    for word in words:

        # Separate punctuation from the word
        match = re.match(r"^([^\w]*)([\w']+)([^\w]*)$", word)

        if match:
            prefix, core, suffix = match.groups()

            corrected = NORMALIZATION_DICT.get(
                core.lower(), core
            )

            normalized_words.append(
                prefix + corrected + suffix
            )
        else:
            normalized_words.append(word)

    result = " ".join(normalized_words)

    # Remove unnecessary extra spaces
    result = re.sub(r"\s+", " ", result).strip()

    # Capitalize the first character
    if result:
        result = result[0].upper() + result[1:]

    return result

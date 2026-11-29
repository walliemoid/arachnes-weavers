
# Arachne's Weavers
# US / UK Crochet Terminology Translator
#
# Author: Wallie Moid
# Purpose: Converts crochet patterns between US and UK terminology!
#
# US and UK crochet use the same stitches, the terminology & abbreviations are different
# because UK counts based off of active loops on hook, while US bases stitch names
# off of the # of times someone has to yarn over.

#regex library, needed to search through string patterns
import re


# US crochet terminology converted into UK terminology
US_TO_UK = {

    # Full stitch names
    "single crochet": "double crochet",
    "half double crochet": "half treble crochet",
    "double crochet": "treble crochet",
    "treble crochet": "double treble crochet",
    "double treble crochet": "triple treble crochet",

    # Stitch abbreviations
    "sc2tog": "dc2tog",
    "hdc": "htr",
    "sc": "dc",
    "dc2tog": "tr2tog",
    "dc": "tr",
    "tr": "dtr",
    "dtr": "trtr",

    # Other crochet terminology
    "gauge": "tension",
    "skip": "miss",
    "yarn over": "yarn round hook", #not to be too american but learning yo is yrh in the UK made me laugh for like 5 min straight 
    "yo": "yrh",
}


# UK crochet terminology converted into US terminology.
UK_TO_US = {

    # Full stitch names
    "double crochet": "single crochet",
    "half treble crochet": "half double crochet",
    "treble crochet": "double crochet",
    "double treble crochet": "treble crochet",
    "triple treble crochet": "double treble crochet",

    # Stitch abbreviations
    "dc2tog": "sc2tog",
    "htr": "hdc",
    "dc": "sc",
    "tr2tog": "dc2tog",
    "tr": "dc",
    "dtr": "tr",
    "trtr": "dtr",

    # Other crochet terminology
    "tension": "gauge",
    "miss": "skip",
    "yarn round hook": "yarn over",
    "yrh": "yo",
}


def translate_pattern(pattern, source_system, target_system):
    """
    Translates a crochet pattern between US and UK terminology.

    Parameters:
        pattern (str): Original crochet pattern
        source_system (str): US or UK
        target_system (str): US or UK

    Returns:
        str: Translated crochet pattern
    """

    # normalize terminology selections.
    source_system = source_system.upper()
    target_system = target_system.upper()

    # validate terminology selections
    if source_system not in ("US", "UK"):
        raise ValueError("Source system must be US or UK.")

    if target_system not in ("US", "UK"):
        raise ValueError("Target system must be US or UK.")

    # validate pattern input
    if not isinstance(pattern, str):
        raise TypeError("Pattern must be text.")

    # return original pattern if no conversion is needed
    if source_system == target_system:
        return pattern

    # select the appropriate conversion dictionary
    if source_system == "US":
        conversions = US_TO_UK
    else:
        conversions = UK_TO_US

    # match longer phrases before shorter abbreviations
    sorted_terms = sorted(
        conversions.keys(),
        key=len,
        reverse=True
    )

    # create a regular expression with word boundaries
    expression = re.compile(
        r"\b(" + "|".join(
            re.escape(term) for term in sorted_terms
        ) + r")\b",
        re.IGNORECASE
    )

    # preserve capitalization during conversion
    def replace_term(match):

        original = match.group(0)
        replacement = conversions[original.lower()]

        if original.isupper():
            return replacement.upper()

        elif original.istitle():
            return replacement.title()

        return replacement

    # Convert the terminology in the pattern
    translated_pattern = expression.sub(
        replace_term,
        pattern
    )

    return translated_pattern


# to test translator
if __name__ == "__main__":

    example_pattern = """
    Round 1: 6 sc in magic ring.
    Round 2: 2 sc in each stitch.
    Round 3: Skip one stitch and yarn over, hdc in each st until end of round
    """

    print("Original US Pattern:")
    print(example_pattern)

    print("\nTranslated UK Pattern:")
    print(translate_pattern(
        example_pattern,
        "US",
        "UK"
    ))

    print("\nTranslated Back to US:")
    print(translate_pattern(
        translate_pattern(example_pattern, "US", "UK"),
        "UK",
        "US"
    ))

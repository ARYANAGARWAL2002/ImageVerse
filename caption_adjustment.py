
import re
import random
from nltk.corpus import cmudict
from nltk.metrics import edit_distance

# Load the CMU Pronunciation Dictionary for rhyming
cmu_dict = cmudict.dict()

def adjust_caption_tone(caption, tone):
    """
    Adjusts the tone of the caption based on the provided tone.

    Args:
        caption (str): The original caption.
        tone (str): The desired tone (e.g., 'formal', 'casual', 'humorous').

    Returns:
        str: The caption with the adjusted tone.
    """
    # Define tone-specific adjustments
    tone_adjustments = {
        'formal': lambda text: re.sub(r'\b(\w*?)\b', lambda match: match.group(1).capitalize(), text),
        'casual': lambda text: re.sub(r'\b([A-Z]\w*)\b', lambda match: match.group(1).lower(), text),
        'humorous': add_humor,
    }

    # Apply the tone adjustment function if available
    adjustment_func = tone_adjustments.get(tone.lower())
    if adjustment_func:
        adjusted_caption = adjustment_func(caption)
    else:
        adjusted_caption = caption

    return adjusted_caption

def adjust_caption_style(caption, style):
    """
    Adjusts the style of the caption based on the provided style.

    Args:
        caption (str): The original caption.
        style (str): The desired style (e.g., 'rhyme', 'alliteration', 'metaphor').

    Returns:
        str: The caption with the adjusted style.
    """
    # Define style-specific adjustments
    style_adjustments = {
        'rhyme': add_rhyme,
        'alliteration': add_alliteration,
        'metaphor': add_metaphor,
    }

    # Apply the style adjustment function if available
    adjustment_func = style_adjustments.get(style.lower())
    if adjustment_func:
        adjusted_caption = adjustment_func(caption)
    else:
        adjusted_caption = caption

    return adjusted_caption

# Helper functions for caption tone adjustments
def add_humor(caption):
    # Add humorous phrases or words at random positions
    words = caption.split()
    humorous_phrases = ["(haha)", "(lol)", "(just kidding)"]
    for i in range(len(words) // 4):  # Add humor at roughly 25% of the word positions
        index = random.randint(0, len(words) - 1)
        words.insert(index, random.choice(humorous_phrases))
    return " ".join(words)

# Helper functions for caption style adjustments
def add_rhyme(caption):
    # Find the last word in the caption
    words = caption.split()
    last_word = words[-1]

    # Find a rhyming word from the CMU Pronunciation Dictionary
    rhyming_word = find_rhyming_word(last_word)

    # Append the rhyming word to the caption
    if rhyming_word:
        rhymed_caption = caption + " " + rhyming_word
    else:
        rhymed_caption = caption + " (no rhyme found)"

    return rhymed_caption

def add_alliteration(caption):
    # Find the first word in the caption
    words = caption.split()
    first_word = words[0]

    # Find alliterative words starting with the same letter
    alliterative_words = [word for word in words if word.startswith(first_word[0])]

    # Emphasize alliterative words with capitalization
    alliterative_caption = " ".join([word.upper() if word in alliterative_words else word for word in words])

    return alliterative_caption

def add_metaphor(caption):
    # Define a list of metaphors
    metaphors = [
        "as bright as the sun",
        "as sweet as honey",
        "as strong as an ox",
        "as gentle as a lamb",
        "as smooth as silk",
    ]

    # Choose a random metaphor and append it to the caption
    metaphor = random.choice(metaphors)
    metaphorical_caption = caption + " (" + metaphor + ")"

    return metaphorical_caption

def find_rhyming_word(word):
    """
    Finds a rhyming word for the given word using the CMU Pronunciation Dictionary.

    Args:
        word (str): The word to find a rhyming word for.

    Returns:
        str: A rhyming word, or None if no rhyming word is found.
    """
    # Get the pronunciation of the word from the CMU dictionary
    try:
        pronunciation = cmu_dict[word.lower()][0]
    except (KeyError, IndexError):
        return None

    # Find words that rhyme with the given word
    rhyming_words = []
    for entry_word, entry_pronunciations in cmu_dict.items():
        for entry_pronunciation in entry_pronunciations:
            if pronunciation[-2:] == entry_pronunciation[-2:]:
                rhyming_words.append(entry_word)

    # Choose a random rhyming word
    if rhyming_words:
        return random.choice(rhyming_words)
    else:
        return None
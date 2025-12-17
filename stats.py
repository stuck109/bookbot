def count_words(text):
    words = text.split()
    return len(words)

def count_chars(text):
    counts = {}
    for char in text:
        lower_char = char.lower()
        if lower_char not in counts:
            counts[lower_char] = 1
        else:
            counts[lower_char] += 1
    return counts




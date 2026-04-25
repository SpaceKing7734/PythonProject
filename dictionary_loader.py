# dictionary_loader.py - Simple helper to read words from a text file

def load_words(filename: str):
    """Load words from dictionary.txt, one word per line."""
    words = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                word = line.strip().lower()   # remove extra spaces and make lowercase
                if word:                      # skip empty lines
                    words.append(word)
    except FileNotFoundError:
        print(f"Error: Could not find dictionary file: {filename}")
    return words
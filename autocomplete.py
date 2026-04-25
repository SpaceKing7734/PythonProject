# autocomplete.py - This is the main program that runs everything

from trie import Trie
from dictionary_loader import load_words

def main():
    trie = Trie()

    # Load all words from the dictionary file and put them in the Trie
    words = load_words("dictionary.txt")
    if not words:
        print("No words loaded from dictionary. Please check dictionary.txt")
        return

    for word in words:
        trie.insert(word)

    print(f"Dictionary loaded with {len(words)} words.")
    print("Type 'quit' to exit.\n")

    while True:
        prefix = input("Enter prefix: ").strip().lower()

        if prefix in ["quit", "exit"]:
            break

        if not prefix:
            print("Please enter a prefix.\n")
            continue

        # Get matching words from the Trie
        suggestions = trie.get_suggestions(prefix)

        print("\nSuggestions:")
        if not suggestions:
            print("No matching words found.")
        else:
            for word in suggestions:
                print(word)
        print()

if __name__ == "__main__":
    main()
1. Make sure all files are in the same folder:
trie_node.py
trie.py
dictionary_loader.py
autocomplete.py
dictionary.txt (with one word per line)

2. Run the program: python autocomplete.py
3. Type a prefix (like app) and press Enter. Type quit to stop.

Algorithm Implemented
I used a Trie (prefix tree) to store the words.
Runtime complexity:

* Building the Trie: O(total characters in all words)
* Each suggestion query: fast (depends on prefix length + number of matches)

Testing
I tested with prefixes like “a”, “app”, “ban”, “xyz”, and empty input.
The program works without crashing and shows clear output.
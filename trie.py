# trie.py - This is the main Trie class that stores all the words

from trie_node import TrieNode
from typing import List

class Trie:
    def __init__(self):
        self.root = TrieNode()        # Every Trie starts with an empty root node

    def insert(self, word: str):
        """Insert a new word into the Trie."""
        current = self.root
        for char in word:             # go through each letter in the word
            current = current.get_or_create_child(char)
        current.is_end_of_word = True   # mark the last node as end of a word

    def get_suggestions(self, prefix: str) -> List[str]:
        """Find all words that start with the given prefix."""
        results = []
        current = self.root

        # First, walk down the Trie following the prefix
        for char in prefix:
            if char not in current.children:
                return results          # prefix not found, return empty list
            current = current.children[char]

        # Now collect every complete word from this point
        self._collect_words(current, prefix, results)
        return results

    def _collect_words(self, node, current_word: str, results: List[str]):
        """Helper method that recursively finds all complete words below this node."""
        if node.is_end_of_word:
            results.append(current_word)   # found a complete word

        # Check all possible next letters
        for char in node.children:
            self._collect_words(node.children[char], current_word + char, results)
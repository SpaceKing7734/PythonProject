# This class represents one node in the Trie tree.
# Each node holds the next letters and whether a word ends here.

class TrieNode:
    def __init__(self):
        self.is_end_of_word = False      # True if this node is the end of a real word
        self.children = {}               # dictionary to hold child nodes (letter -> TrieNode)

    # Helper to get or create the next letter's node
    def get_or_create_child(self, char):
        if char not in self.children:
            self.children[char] = TrieNode()
        return self.children[char]
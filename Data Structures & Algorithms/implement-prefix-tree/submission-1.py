class TrieNode:
    def __init__(self):
        # self.end = False
        self.children = {}

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        self.seen = set()

    def insert(self, word: str) -> None:
        curr = self.root
        self.seen.add(word)
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

    def search(self, word: str) -> bool:
        return word in self.seen

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return True
        
        
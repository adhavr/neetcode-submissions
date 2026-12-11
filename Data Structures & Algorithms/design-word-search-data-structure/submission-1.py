class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.end = True

    def search(self, word: str) -> bool:
        def dfs(curr, word):
            if len(word) == 1:
                if word == ".":
                    for child in curr.children.keys():
                        if curr.children[child].end:
                            return True
                    return False
                if word in curr.children.keys() and curr.children[word].end == True:
                    return True
                return False
            if word[0] == ".":
                for child in curr.children.keys():
                    if dfs(curr.children[child], word[1:]):
                        return True
                return False
            elif word[0] in curr.children:
                return dfs(curr.children[word[0]], word[1:])
            return False
        return dfs(self.root, word)



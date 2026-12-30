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
        
        def dfs(i, node):
            if (i == len(word)):
                return node.end
            
            if word[i] == ".":
                for child in node.children:
                    if (dfs(i + 1, node.children[child])):
                        return True
                return False
            if word[i] in node.children:
                return dfs(i + 1, node.children[word[i]])
            return False
        return dfs(0, self.root)
                

class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        curr = root
        for word in words:
            for c in word:
                if (c not in curr.children):
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.end = True
            curr = root
        
        output = set()
        layout = board.copy()
        x = len(board)
        y = len(board[0])
        
        def backtrack(row, col, node, word):
            if (row >= x or col >= y or row < 0 or col < 0):
                return
            letter = board[row][col]
            if letter not in node.children:
                return
            
            node = node.children[letter]
            word += letter
            if (node.end):
                output.add(word)

            board[row][col] = "_"
            backtrack(row + 1, col, node, word)
            backtrack(row - 1, col, node, word)
            backtrack(row, col + 1, node, word)
            backtrack(row, col - 1, node, word)
            board[row][col] = letter

        for r in range(x):
            for c in range(y):
                backtrack(r, c, root, "")
        return list(output)

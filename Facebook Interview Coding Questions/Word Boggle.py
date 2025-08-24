def word_boggle(board, dictionary):
    rows, cols = len(board), len(board[0])
    result = set()

    def dfs(r, c, node, path):
        if 'END' in node:
            result.add(path)
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] not in node:
            return
        temp = board[r][c]
        node = node[temp]
        board[r][c] = '#'
        for dr, dc in [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]:
            dfs(r+dr, c+dc, node, path+temp)
        board[r][c] = temp

    trie = {}
    for word in dictionary:
        curr = trie
        for c in word:
            curr = curr.setdefault(c, {})
        curr['END'] = True

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie, "")

    return list(result)

if __name__ == "__main__":
    board = [
        ['G','I','Z'],
        ['U','E','K'],
        ['Q','S','E']
    ]
    dictionary = ["GEEKS", "FOR", "QUIZ", "GO"]
    print(word_boggle(board, dictionary))

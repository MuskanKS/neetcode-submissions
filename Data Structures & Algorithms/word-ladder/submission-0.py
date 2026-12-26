class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word = set(wordList)

        if endWord not in word:
            return 0

        q = deque()
        q.append((beginWord, 1))

        word.discard(beginWord)

        while q:
            curr, dist = q.popleft()
            if curr == endWord:
                return dist

            for i in range(len(curr)):
                for ch in ("abcdefghijklmnopqrstuvwxyz"):
                    newWord = curr[:i] + ch + curr[i + 1:]
                    if newWord in word:
                        q.append((newWord, dist + 1))
                        word.remove(newWord)

        return 0

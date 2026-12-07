from collections import defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        adj = defaultdict(list)

        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                pat = word[:i] + "*" + word[i + 1:]
                adj[pat].append(word)
        
        res = 0
        sn = set()
        q = deque([beginWord])
        while q:
            res += 1
            for i in range(len(q)):
                word = q.popleft()
                sn.add(word)
                if word == endWord:
                    return res
                for i in range(len(word)):
                    pat = word[:i] + "*" + word[i + 1:]
                    for next_word in adj[pat]:
                        if next_word not in sn:
                            q.append(next_word)
                            sn.add(next_word)
        return 0


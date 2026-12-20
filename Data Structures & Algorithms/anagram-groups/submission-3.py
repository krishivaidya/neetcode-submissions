class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def buildcount(word):
            freq = [0] * 26
            for i in word:
                freq[ord(i) - ord('a')] += 1
            return tuple(freq)
        

        store = defaultdict(list)
        for i,j in enumerate(strs):
            res = buildcount(strs[i])
            store[res].append(j)

        return list(store.values())
        


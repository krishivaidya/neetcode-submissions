class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        store = {}

        for i in range(len(s)):
            store[s[i]] = 1 + store.get(s[i], 0)
            store[t[i]] = store.get(t[i], 0) - 1

        for i in store.values():
            if i != 0:
                return False 

        return True


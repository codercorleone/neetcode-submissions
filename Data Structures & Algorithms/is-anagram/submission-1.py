class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dct = {}
        for i in range(len(s)):
            if s[i] in dct:
                dct[s[i]] = dct[s[i]] + 1
            elif s[i] not in dct:
                dct[s[i]] = 1
            if t[i] in dct:
                dct[t[i]] = dct[t[i]] - 1
            elif t[i] not in dct:
                dct[t[i]] = -1
        return not any(dct.values())

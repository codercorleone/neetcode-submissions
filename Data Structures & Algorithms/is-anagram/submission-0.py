class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap1 = {}
        hashMap2 = {}
        for i in s:
            if i in hashMap1:
                hashMap1[i] += 1
            else:
                hashMap1[i] = 1
        for j in t:
            if j in hashMap2:
                hashMap2[j] += 1
            else:
                hashMap2[j] = 1
        return hashMap1 == hashMap2
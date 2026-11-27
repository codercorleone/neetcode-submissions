class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        import string
        def return_base_dict():
            return dict.fromkeys(string.ascii_lowercase, 0)
        def return_str_anagram(base_dict,st):
            for chr in st:
                base_dict[chr] = base_dict[chr] + 1
            return base_dict
        output = []
        str_anagrams = {}
        for st in strs:
            anagram = return_str_anagram(return_base_dict(),st)
            str_anagram = str(anagram)
            if str_anagram in str_anagrams:
                str_anagrams[str_anagram].append(st)
            else:
                str_anagrams[str_anagram] = [st]
        return list(str_anagrams.values())
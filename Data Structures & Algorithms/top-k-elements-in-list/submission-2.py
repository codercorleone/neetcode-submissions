class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        freq_dict = dict(Counter(nums))
    
        freq_dict_2 = {}
        for key, value in freq_dict.items():
            if value not in freq_dict_2:
                freq_dict_2[value] = []
            freq_dict_2[value].append(key)
        freq_list = [False] * (len(nums)+1)
        for key,value in freq_dict_2.items():
            freq_list[key] = True
        freq_list2 = []
        for i in range(len(freq_list)-1, -1, -1):
            if freq_list[i] and len(freq_list2) < k:
                freq_list2.extend(freq_dict_2[i])
        return freq_list2

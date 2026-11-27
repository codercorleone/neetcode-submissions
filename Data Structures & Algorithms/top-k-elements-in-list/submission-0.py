class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            if num not in freq_dict:
                freq_dict[num] = 1
            else:
                freq_dict[num] += 1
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
            if freq_list[i]:
                freq_list2.extend(freq_dict_2[i])
        return freq_list2[:k]

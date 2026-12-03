class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dct = {}
        if len(nums) == 0:
            return 0
        for i, element in enumerate(nums):
            if element not in dct:
                dct[element] = False
            else:
                continue
        for element in dct:
            if element -1 not in dct:
                dct[element] = True
        max_len = 1
        for element in dct:
            length = 1    
            if dct[element]:
                current_element = element
                next_element = True
               
                while next_element:
                    if current_element + 1 in dct:
                        length += 1
                        current_element += 1
                    else:
                        next_element = False
            if length > max_len:
                max_len = length
        return max_len

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct = {}
        for i, value in enumerate(nums):
            if target-value in dct:
                return [dct[target-value],i]
            else:
                if value in dct:
                    pass
                else:
                    dct[value] = i


        
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for i, num in enumerate(nums):
            shortfall = target - num
            if shortfall in hashMap:
                return [hashMap[shortfall], i]
            elif num in hashMap:
                continue
            else:
                hashMap[num] = i
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_dict = {"idx":[]}
        product = 1
        for i, num in enumerate(nums):
            if num == 0:
                zero_dict["idx"].append(i)
                if len(zero_dict["idx"]) > 1:
                    return [0] * len(nums)
                continue
            product = product * num

        if len(zero_dict["idx"]) == 1:
            arr = [0] * len(nums)
            arr[zero_dict["idx"][0]] = product
            return arr
        return [int(product // num) for num in nums]

        
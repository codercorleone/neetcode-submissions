class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        hindi_arr = [0] * len(nums)
        urdu_array = [0] * len(nums)
        prod = 1
        for i in range(len(nums)):
            prod = prod * nums[i]
            hindi_arr[i] = prod
        prod = 1
        for i in range(len(nums)-1, -1, -1):
            prod = prod * nums[i]
            urdu_array[i] = prod
        output = [0] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                output[i] = urdu_array[i+1]
            elif i == len(nums) - 1:
                output[i] = hindi_arr[i-1]
            else:
                output[i] = hindi_arr[i-1] * urdu_array[i+1]
        return output


        
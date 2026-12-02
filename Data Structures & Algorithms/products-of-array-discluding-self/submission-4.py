class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        curr = [1] * len(nums)
        product = 1

        for i in range(0,len(nums)):
            curr[i] = curr[i] * product
            product = product * nums[i]
        reverse_p = 1
        for j in range(len(nums)-1,-1,-1):
            curr[j] = curr[j] * reverse_p
            reverse_p = reverse_p * nums[j]

        return curr



        
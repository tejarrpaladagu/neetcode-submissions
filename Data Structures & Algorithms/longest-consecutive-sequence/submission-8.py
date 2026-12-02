class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = set(nums)
        tracker = 1
        if not nums:
            return 0

        result = 1
        for i in range(len(nums)):
            curr = nums[i]
            if curr - 1 not in lookup:
                tracker = 1
                while(curr + 1 in lookup):
                    tracker += 1
                    curr += 1
                result = max(result, tracker)

        return result

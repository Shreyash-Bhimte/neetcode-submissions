class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        low ,high = 0,0
        sums = 0
        res = float('inf')
        while high < len(nums):
            sums += nums[high]
            while sums >= target:
                length = high - low + 1
                res = min(res,length)
                sums -= nums[low]
                low += 1
            high += 1
        return 0 if res == float('inf') else res
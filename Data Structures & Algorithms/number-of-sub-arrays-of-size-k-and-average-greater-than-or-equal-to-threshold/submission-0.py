class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        low, high,sums = 0, k-1,0
        for i in range(low,high+1,1):
            sums = (sums + arr[i])
        res = 0
        while high < len(arr):
            if sums >= k*threshold:
                res += 1
            low += 1 
            high += 1 
            if high == len(arr):
                break
            sums = (sums - arr[low-1] + arr[high])
            avg = sums/k
        
        return res

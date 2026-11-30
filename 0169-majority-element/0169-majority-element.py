class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
        d={}

        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if d[i] > n//2:
                return i 
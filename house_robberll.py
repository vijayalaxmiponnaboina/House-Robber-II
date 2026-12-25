class Solution:
    def rec(self,i,j,nums,dp):
        n=len(nums)
        if i>j:
            return 0
        if dp[i] == -1:
            take=nums[i]+self.rec(i+2,j,nums,dp)
            not_take=self.rec(i+1,j,nums,dp)
            dp[i]=max(take,not_take)
        return dp[i]

    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        dp1=[-1]*n
        dp2=[-1]*n
        if n == 1:
            return nums[0]

        case1=self.rec(0,n-2,nums,dp1)
        case2=self.rec(1,n-1,nums,dp2)
        return max(case1,case2)
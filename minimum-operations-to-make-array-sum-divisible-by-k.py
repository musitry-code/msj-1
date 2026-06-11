class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        t=0
        if sum(nums)%k!=0:
            for i in range(len(nums)):
                if sum(nums)%k==0:
                    break
                for j in range(nums[i]):
                        nums[i]-=1
                        t+=1
                        if sum(nums)%k==0:
                                return(t)
                                break
                        if nums[i]==0:
                                break
        else:
            return(0)
        

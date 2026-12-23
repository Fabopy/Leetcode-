class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        underscore = []
        for i in nums:
            c = nums.count(i)
            if c > 1:
                nums.remove(i)
                underscore.append('_')
                 
        k = len(nums)
        nums.extend(underscore)
        
        return nums
    
underscore = []        
nums = [1,1,1,1]      
        
print(Solution().removeDuplicates(nums))

#%%
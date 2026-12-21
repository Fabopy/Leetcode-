class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        indices = []
        for i in range(n):
            for j in range(i + 1, n):
                suma = nums[i] + nums[j]
                if suma == target:
                    index = [i, j]
                    indices.extend(index)
                    break
                    
        return indices
    
    
nums = [3,2,4]

s = Solution().twoSum(nums, target = 6)
print(s)

                    
                    
                
    
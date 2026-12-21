
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if (x > 2e31 - 1) or (x < -2e31 - 1):
            raise ValueError(f'x no puede ser mayor a 2e31 - 1 o menor a -2e31 - 1')
            
        xstr = str(x)
        xinv = xstr[::-1]
        
        if xstr == xinv:
            return True
        else:
            return False
        
        
print(Solution().isPalindrome(10))
        

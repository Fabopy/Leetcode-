class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        contador = 0
        substring = s[0] 
        contador += 1
        for i in range(1, len(s)):
            letra = s[i] #b
            if letra in substring:
                contador += 1
                reset = ''
                substring = reset
                substring += letra
                continue
            substring += letra 
            max_length = len(substring)

        if contador == len(s):
            max_length = 1

        return max_length


s = "pwwkew"
print(Solution().lengthOfLongestSubstring(s))
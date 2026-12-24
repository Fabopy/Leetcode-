class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        contador = 0
        substring = s[0]  #a
        contador += 1
        substrings_list = []
        for i in range(1, len(s)):
            letra = s[i] #b
            if letra in substring:
                substrings_list.append(substring) #abc
                contador += 1 
                reset = '' 
                substring = reset 
                substring += letra #a
                continue
            substring += letra #ab
            max_length = len(substring) #2

        if contador == len(s):
            return 1
        
        if contador == 1:
            return len(s)
            
        max_length = max(len(l) for l in substrings_list)

        return max_length


s = "mq"
print(Solution().lengthOfLongestSubstring(s))

#%%
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        contador = 0
        substring = s[0] # a
        contador += 1
        for i in range(1, len(s)):
            letra = s[i] #b
            if letra in substring:
                contador += 1
                reset = ''
                substring = reset
                substring += letra
                continue
            substring += letra # 'pw'
            max_length = len(substring)

        if contador == len(s):
            max_length = 1

        return max_length




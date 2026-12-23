
val = {'(' : 1, ')' : -1, '[' : 2, ']' : -2, '{' : 3, '}' : -3}

class Solution:
    def isValid(self, s: str) -> bool:
        #Si el string ingresado tiene una longitud impar entonces sabemos que es falsa 
        n = len(s)
        if n % 2 != 0:
            return False
        
        ilegal = [')', ']', '}']
        
        if any(s.startswith(i) for i in ilegal):
            return False
        
        suma = 0
        lista_valores = []
        for i in s: #]
            if val.get(i) > 0: #val.get('[') = 2
                conds = val.get(i) #2
                lista_valores.append(conds)
                suma += val.get(i) #3
            else:
                condn = val.get(i) #val.get(']') = -2
                lista_valores.append(condn)
                if lista_valores[-1] + lista_valores[-2] != 0:
                    lista_valores = []
                    return False
                suma += val.get(i)
                
        if suma == 0:
            return True
        else:
            return False
        
s = "){"
print(Solution().isValid(s))


            
            
#%%

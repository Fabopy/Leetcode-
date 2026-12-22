
numeros = ['I', 'V', 'X', 'L', 'C', 'D', 'M']
valores = dict(I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000)

class Solution:
    def romanToInt(self, s : str) -> int:
        s = [i.capitalize() for i in s]
        if (len(s) < 1) or (len(s) > 15):
            raise ValueError(f'El número ingresado tiene que ser menor a 16 letras: {len(s)} letras ingresadas')
        suma = 0
        
        for i in range(len(s) - 1):
            if valores.get(s[i]) < valores.get(s[i + 1]):
                suma -= valores[s[i]]
            else:
                suma += valores.get(s[i])
    
        suma += valores.get(s[-1])
                          
        return suma
    
s = 'III'
print(Solution().romanToInt(s))
    
    
    
    
        
    
        
        

    
    

    
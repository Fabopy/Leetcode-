
numeros = ['I', 'V', 'X', 'L', 'C', 'D', 'M']
valores = dict(I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000)

def romanToInt(s : str) -> int:
    s = [i.capitalize() for i in s]
    if (len(s) <= 1) or (len(s) >= 15):
        raise ValueError(f'El número ingresado tiene que ser menor a 16 letras: {len(s)} letras ingresadas')
    
    suma = 0
    p = s[0]
    
    for i in range(1, len(s)):
        if i not in numeros:
            raise ValueError(f'La letra {s[i]} no corresponde a un número romano')
        
        if valores.get(p) < valores.get(s[i]):
            suma 
        
        
        suma += valores.get(i)
        
    return suma
                      
num = 'III'
print(romanToInt(num))
    
    
    
        
    
        
        

    
    

    
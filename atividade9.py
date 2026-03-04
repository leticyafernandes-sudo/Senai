maior = float()     
menor = float()
soma = 0
acima_100 = 0
for cont in range(10):
    tempertura = float(input(f"diigite a {cont + 1} temperatura:"))
    soma += tempertura
    if cont == 0:
        maior = tempertura
        menor = tempertura
    if tempertura > maior:
        maior = tempertura 
    if tempertura < menor:
            menor = tempertura 
    if tempertura > 100:
        acima_100 += 1 
media = soma/10

print(f"A maior temperatura foi {maior}")        
print(f"A menor temperatura foi {menor}")        
print(f"A media temperatura foi {media}")        
print(f"A temperatura ultrapassou 100°c {acima_100} vezes")
nome = input("digite seu nome")
idade = int(input("digite sua idade"))

#repete quando a idade for valida 
while idade > 120 or idade < 0:
    idade = int(input("idade(anos completou -ate 120 anos)"))
    print ("voce ja viveu ",dias_vida,"dias")
dias_vida = idade * 365
print(f"{nome}, voce viveu{dias_vida}")
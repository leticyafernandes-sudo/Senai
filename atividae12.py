estoque = {}
print ("bem-vindo ao sistema de gestão de estoque. desenvolvido por Leticya Schizzi")
while True:
    operação = input ("deseja registrar a entrada e saída de produtos?(digite'entrada'ou'saida')ou sair").lower()
    
    if operação not in ['entrada', saída]:
        print("operação invalida.")
        continue
    if operação == 'sair':
        break
    produto = input("nome do produto:").strip()
    qtd = int(input("quantidade:")) 
    if operação == 'entrada':
        estoque[produto] = estoque.get (produto, 0 ) + qtd
    elif operação == 'saída'
         if estoque.get(produto, 0) >= qtd
         estoque[produto] -= qtd
    else:
            print("Erro:produto inexistente ou estoque insuficiente.")


print("\n ---Estoque Final---")
for p, q in estoque.items():
    print (f"{p}:{q}")   

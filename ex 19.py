produto=float(input('Digite o valor do produto: '))
if produto>100 and produto<=500:
    desconto=produto*0.10
    descoontofinal=produto-desconto
    print(f'o Produto tem um desconto de 10%: {descoontofinal:.2f}')
elif produto>500:
    desconto=produto*0.20
    descoontofinal=produto-desconto
    print(f'O produto tem um desconto de 20%: 567{descoontofinal:.2f}')
else:
    print('Esse produto não tem promoção')

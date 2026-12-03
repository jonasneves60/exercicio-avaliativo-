n1=float(input('Digite um número:'))
n2=float(input('Digite outro número:'))
n3=float(input('Digite o ultimo número:'))
if n1>=n2 and n1>=n3:
    print(f'O maior numero é {n1}')
elif n2>=n3 and n2>=n1:
    print(f'O maior número é o {n2}')
else:
    print(f'O maior número é o {n3}')
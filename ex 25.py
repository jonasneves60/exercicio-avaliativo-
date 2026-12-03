idade=int(input('Qual a sua idade?'))
doc=input('Você possui documento?').lower()
if idade >= 18 and doc=='sim':
    print('Entrada liberada')
else:
    print('Entrada negada')

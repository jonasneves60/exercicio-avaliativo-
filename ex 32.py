numeros = '0123456789'
senha = input('Digite sua senha: ')
tem_numero = False
for c in senha:
    if c in numeros:
        tem_numero = True
if tem_numero and len(senha) >= 6:
    print('Senha válida')
else:
    print('Senha inválida')
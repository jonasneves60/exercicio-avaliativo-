user=('admin','user')
usuario_digitado=input('Digite o nome do usuario:')
senha='1234'
senha_digitada=input('Digite a senha do usuario:')
if usuario_digitado in user and senha==senha1:
    print('Usuario logado com sucesso')
else:
    print('Usuario negado')
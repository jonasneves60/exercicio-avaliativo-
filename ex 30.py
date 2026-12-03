cargo=input('Digite o seu cargo:').lower()
ação_digitada=input('Digite sua ação:').lower()
if cargo=='admin':
    print('Acesso permitido. Você tem todas as ações!')
elif cargo=='editor'and  ação_digitada in ('ler','editar'):
    print('Acesso permitido')
elif cargo=='visitante' and ação_digitada in('ler'):
    print('Acesso permitido')
else:
    print('Acesso negado')

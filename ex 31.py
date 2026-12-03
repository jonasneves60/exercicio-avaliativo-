interesse=input('Qual area de interesse?').lower()
nivel=input('Seu nivel nessa área é iniciante ou avançado?').lower()
if interesse in ('tecnologia','arte') and nivel=='iniciante':
    print('Você está no curso básico!')
elif interesse in ('tecnologia','arte') and nivel=='avançado':
    print('Curso avançado')
else:
    print('Curso geral')
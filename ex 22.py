n1=float(input('Digite o numero: '))
n2=float(input('Digite outro numero: '))
operacão=input('E uma operação [+] [-] [*] [/]: ')
if operacão=='+':
    print(n1+n2)
elif operacão=='-':
    print(n1-n2)
elif operacão=='*':
    print(n1*n2)
elif operacão=='/':
    if n2==0:
        print('Não é possivel dividir por 0')
    else:
        print(n1/n2)
else:
    print('Essa operação não está na lista')
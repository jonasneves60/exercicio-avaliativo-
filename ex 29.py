letras='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
numeros='0123456789'
placa=input('Digite a placa:').strip().upper()
if placa[0] in letras and placa[1] in letras and placa[2] in letras:
    if placa[3] in numeros and placa[4] in numeros and placa[5] in numeros and placa[6] in numeros:
        print('A placa está valida')
    else:
        print('Está invalida')






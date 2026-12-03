letras='abcdefghijklmnopqrstuvwxyz'
numero='0123456789'
digite=input('Digite algo:').lower()
if digite in letras:
    print(f'A  letra {digite} está em {letras}.')
elif digite in numero:
    print(f'O Numero {digite} está em {numero}.')
else:
    print(f' Outro símbolo {digite} ')

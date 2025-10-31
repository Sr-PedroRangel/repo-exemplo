''' 1. Contagem de 1 a 10
tipo : for simples.
Obejtivo: Imprimir um número de 1 a 10 na tela

'''

for c in range(1, 11):
    print(c)


'''2. Tabuada de um número:
tipo: for simples.
Objetivo: Solicitar ao usuário um número e imprimir a tabuada desses números de 1 a 10.

'''
tabuada = int(input("Insira o número da tabudada desejada:"))
for t in range(1,11):
    print(f'Tabuada de {tabuada}: {tabuada} X {t} = {tabuada*t}')



'''3. Soma de números pares:
tipo: for com condição.
Objetivo: calcular a soma dos números pares de 1 a 100.

'''
nump = 0

for par in range(1, 101):
    if par %  2 == 0:
        nump = nump + par

print(f'A soma total dos números pares de 1 a 100 é:{nump} ')


soma_par = 0
numero = 1
while numero <= 100:
    if numero %  2 == 0:
        soma_par = soma_par + numero
    numero = numero + 1

print(f'A soma total dos números pares de 1 a 100 é:{nump} ')
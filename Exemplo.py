n1 = int(input("Digite um número: "))

if n1 >= 0:
    print("É um número inteiro")
else:
    print("Não é um número inteiro")


n2 = int(input("Digite um número:"))
if n2 % 2 == 0:
    print(f'O número {n2} é par')
else:
    print(f'O número {n2} é impar.')


""" Peça ao usuário para digitar uma nota entre 0 e 10.
O programa deve mostrar a seguinte mensagem:
Excelente, se a nota for maior ou igual a 9
Bom, se a nota for maior ou igual a 7 e menor que 9
Regular, se a nota for maior entre 5 e 6,9
Insuficiente, se a nota for menor que 5"""


""" Mostre o seguninte menu da tela:
1 - somar
2 - subtrair
3 - multiplicar
4 - dividir

Peça ao usuário para escolher uma opção (1,2 3 ou 4)
'Você escolheu somar' se a opção for 1 
'Você escolher subtrair' se a opção for 2
'Você escohleu multiplicação se a opção for 3
'Você escolheu divisao se a opção for 4
"""


nota = int(input("Digite uma nota:"))
if nota >= 9:
    print("Excelente")
elif nota >= 7 and nota <= 9:
    print("Bom")
elif nota >= 5 and nota <= 6.9:
    print("Regular")
else:
    print("Insuficiente")




op = int(input("Escolha a sua opção: \n 1-Somar \n 2-Subtrair \n 3- Multiplicar \n 4 - Dividar: \n"))
if op == 1:
    print("Você escolheu somar")
elif op == 2:
    print("Você escolher subtrair")
elif op == 3:
    print("Você escolheu multiplicar")
elif op == 4:
    print("Você escolher dividir.")
else:
    print("Opção inválida.")



idade1 = int(input("Digite sua idade:"))
estudante = input("Você é um estudante ?")
if idade1 <= 12 and (estudante == 'Sim' or estudante == 'sim'):
    print("Entrada Gratuita")
else:
    print("Entrada paga")
'''Exercícios

1. Saudação Simples
Crie variáveis com seu nome e sua idade, depois imprima uma saudação usando essas

2. Soma de dois números
Atribua dois números a variáveis, depois imprima o resultado

3. Mistruta de tipos
Use variáveis de tipos diferentes e imprima todas elas juntas
'''


#EXERCÍCIO 1 - SAUDAÇÃO SIMPLES
nome = "Pedro"
idade =  22

print("Olá telespectador meu nome é:" ,nome, "e tenho " ,idade, "anos")

#EXERCÍCOS 2 - SOMA DE DOIS NÚMEROS

numero1 = 10
numero2 = 50

print("O resultado da soma é:",numero1 + numero2)

#EXERCÍCIO 3 - Mistura de tipos

nome = "Caio"
idade = 50

print(f'O nome que eu usei de teste foi {nome} e ele tem {idade} de idade')

#Exercícios de uso do print
#1 - Exercício 1
'''[f-string] Mostre na tela uma frase como:
    "Olá, Luis! Você tem 38 anos."'''

nome = input("Digite o seu nome: \n")
idade = int(input("Digite a sua idade:\n"))

print(f'Seja bem vindo usuário {nome}, sua idade é:{idade}')

#Exercício 2 [concatenação] Peça ao usuário o nome de uma cidade e de um estado. Mostre Você mora em São Paulo, Sp.

cidade = input("Digite sua cidade:\n")
estado = input("Digite seu estado: \n")

print("Você mora na cidade de " + cidade + ',' + estado)

#Exercício 3
''' [virgula] Crie variaveis e mostre:
    "O gato tem 4 anos." '''
animal = "gato"
idade = "4"

print("O", animal, "tem", idade, "anos")

#Exercício 4
''' [.format()] Crie variáveis e mostre:
    "As notas foram 8.5 e 9.0, a média é 8.75." '''
nota1 = 8.5
nota2 = 9.0
media = (nota1 + nota2) /2

print("Suas notas foram {n1} , {n2} e a sua média é: {m}".format( n1 = nota1, n2= nota2, m = media))



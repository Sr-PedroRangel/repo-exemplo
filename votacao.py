'''
Crie um **algoritmo em Python** que receba:

- O nome de uma pessoa
- A idade dela

    E mostre:

- “Pode votar” se tiver 16 anos ou mais.
- “Não pode votar ainda” se tiver menos de 16.
'''

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade:"))

if idade >= 16:
    print(f'Olá {nome}, por ter {idade} anos de idade , você está apto a votar.')
else:
    print(f"Olá {nome}, infelizmente por ter {idade} anos de idade, você não pode votar. ")
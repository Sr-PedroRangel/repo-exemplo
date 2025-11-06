'''

'''


'''1. Número positivo ** (Corrigido)
Peça ao usuário para digitar um número inteiro.
Mostre "Número positivo" se o número for maior que zero.'''

numero_inteiro = int(input("Digite um número inteiro: "))
if numero_inteiro > 0:
    print("Número positivo")

#-------------------------------------------------------------------------
'''
2. Verificação de idade
Peça a idade do usuário.
Se for maior ou igual a 18, mostre "Maior de idade", caso contrário, "Menor de idade".
'''
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")
#-------------------------------------------------------------------------
'''3. Par ou ímpar
Peça um número inteiro.
Mostre "Par" se o número for divisível por 2, caso contrário, mostre "Ímpar".
'''
numero = int(input("Digite um número: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")
#---------------------------------------------------------------------------
'''4. Classificação da nota
Peça uma nota de 0 a 10.
Mostre:

"Excelente" se nota ≥ 9

"Bom" se nota ≥ 7

"Regular" se nota ≥ 5

"Insuficiente" se nota < 5
'''
nota = float(input("Digite uma nota de 0 a 10: "))
if nota >= 9:
    print("Excelente")
elif nota >= 7:
    print("Bom")
elif nota >= 5:
    print("Regular")
else:
    print("Insuficiente")
#--------------------------------------------------------------------------------
'''5. Maior de dois números **(Corrigido)
Peça dois números inteiros.
Mostre qual deles é o maior.
Se forem iguais, mostre "Os números são iguais."'''

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
if num1 > num2:
    print(f'{num1} é maior que {num2}')
elif num1 < num2:
    print(f'o número {num2} é maior que {num1}')
else:
    print("Os números são iguais")
#-------------------------------------------------------------------------------
''' 6. Pode dirigir
Peça a idade e se o usuário tem carteira de motorista (s ou n).
Mostre "Pode dirigir" se tiver 18 anos ou mais e tiver carteira.
'''
idade_dir = int(input("Digite sua idade: "))
carteira = input("Tem carteira de motorista? (s/n): ").strip().lower()
if idade_dir >= 18 and carteira.lower() == "s":
    print("Pode dirigir")
else:
    print("Não pode dirigir")
#-----------------------------------------------------------------------------
'''
7. Fim de semana **(Corrigido)
Peça o dia da semana (ex: segunda, terça, sábado).
Mostre "É fim de semana" se for sábado ou domingo, caso contrário mostre "Dia útil."'''
dia_semana = input("Que dia é hoje: : ").strip().lower()
if dia_semana == "sábado" or dia_semana == "sábado" or dia_semana == "domingo":
    print("Fim de semana.")
else:
    print("Dia útil.")
#------------------------------------------------------------------------------------
''' 8. Entrada gratuita **(Corrigido)
Peça a idade e se o usuário é estudante (s ou n).
A entrada é gratuita se a pessoa tiver menos de 12 anos ou for estudante.'''
idade = int(input("Digite sua idade: "))
estudante = input("Você é um estudante?").strip().lower()
if idade < 12 or estudante == "s":
    print("Entrada Gratuita")
else:
    print("Você não tem direito aentrada gratuita!!")
#------------------------------------------------------------------------------------
''' 9. Pode acessar o sistema  **(Corrigido)
Peça um nome de usuário e uma senha.
Permita o acesso apenas se o usuário for “admin” e a senha for “1234”.
Caso contrário, mostre "Acesso negado."
'''
login = input("Digite seu login: ").strip()
senha = input("Digite sua senha: ").strip()
if login == "admin" and senha == '1234':
    print("Acesso autorizado")
else:
    print("Acesso negado.")
#-------------------------------------------------------------------------------
''' 10. Chuva e guarda-chuva
Pergunte se está chovendo (s ou n).
Se não estiver chovendo, mostre "Pode sair sem guarda-chuva.", senão mostre "Leve o guarda-chuva!"
(use o operador not).'''
chuva = input("Está chovendo? (s/n): ").strip().lower()
if not chuva == 's':
    print("Pode sair sem guarda-chuva!")
elif chuva == 's':
    print("Leve o guarda-chuva!")
elif chuva != "s" or chuva != "n":
    print("Opção não reconhecida.")
#-------------------------------------------------------------------------------------
''' 11. Loja de descontos ** (Corrigido)
Peça o valor da compra (float) e se o cliente tem cupom (s ou n).
Se o valor for acima de 100 ou tiver cupom, aplique 10% de desconto e mostre o novo valor.
Caso contrário, mostre o valor original.'''
compra = float(input("Digite o valor da compra:"))
cupom = input("Tem cupom? (s/n): ").strip().lower()
if compra > 100 or cupom == "s":
    compra -= compra * 0.10
    print(f'O valor da compra foi {compra:.2f}')
else:
    print(f'O valor da compra foi {compra:.2f}')
#-----------------------------------------------------------------------------------------
''' 12. Cadastro de usuário **(Corrigido)
Peça o nome (str), idade (int) e se o usuário concorda com os termos (s ou n).
Mostre "Cadastro concluído" apenas se o usuário tiver idade ≥ 13 e tiver respondido “s”.'''

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
termos = input("Você concorda com os termos? (s/n): ").strip().lower()
if idade >= 13 and termos == 's':
    print("Cadastro Concluído")
else:
    print("Cadastro negado")
#-----------------------------------------------------------------------------------
''' 13. Classificação de IMC
Peça o peso (float) e a altura (float).
Calcule o IMC: peso / (altura²).
Mostre:

Abaixo do peso se IMC < 18.5

Peso normal se IMC entre 18.5 e 24.9

Sobrepeso se IMC entre 25 e 29.9

Obesidade se IMC ≥ 30'''

peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso / (altura ** 2)
if imc < 18.5:
    print(" Você está abaixo do peso")
elif imc >= 18.5 and imc < 25:
    print("Você está no peso normal")
elif imc >= 25 and imc < 30:
    print("Você está com sobrepeso.")
elif imc >= 30:
    print("Você está com obesidade.")
#-------------------------------------------------------------------------------------------
''' 14. Verificação de login com tentativa ** (Corrigido)
Peça o nome de usuário e senha.
Se usuário for “admin” e senha “1234”, mostre "Login bem-sucedido."
Caso contrário, pergunte se o usuário quer tentar novamente (s ou n).
Se responder “s”, mostre "Tente novamente.", senão mostre "Acesso encerrado."'''

login = input("Digite seu login: ").strip().lower()
senha = input("Digite sua senha: ").strip().lower()

if login == "admin" and  senha == '1234':
    print("Login bem sucedido!")
else:
    opcao = input("Deseja tentar novamente? (s/n): ").strip().lower()
    if opcao == 's':
        print("Tente novamente.")
    print("Acesso encerrado. ")
#---------------------------------------------------------------------------------
''' 
15. Sistema de aprovação de bolsa ** (CORRIGIDO)
Peça a renda mensal (float) e a nota (float).
O aluno tem direito à bolsa se a renda for menor que 2000 e a nota maior ou igual a 8.
Mostre "Aprovado para bolsa" ou "Não aprovado."
'''
renda = float(input("Digite sua renda mensal: "))
nota = float(input("Digite sua nota: "))
if renda < 2000 and nota >= 8.0:
    print("Aprovado para bolsa")
else:
    print("Não aprovado.")


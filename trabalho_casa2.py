''' BLOCO 1 — Incrementadores e Decrementadores
Contagem simples
Crie uma variável x = 0 e incremente-a em 1 cinco vezes.
Mostre o valor final.
'''
from trabalho_casa import senha

x = 0
for n in range(1,6):
    x = x +1

print(x)
#-------------------------------------------------------------------------------
'''
Contagem regressiva
Peça um número ao usuário e faça uma contagem regressiva até zero, decrementando 1 a cada iteração.
Mostre todos os números no processo.
'''
#--------------------------------------------------------------------------------
numero = int(input("Digite um número para a contagem regressiva: "))

while numero >= 0:
    print(numero)
    numero -= 1
#---------------------------------------------------------------------------
'''
Dobro acumulado
Inicie com valor = 1 e incremente-o dobrando a cada vez (valor *= 2) até que ele seja maior que 100.
Mostre todos os valores intermediários.
'''
valor = 1

while valor <= 128:
    print(valor)
    valor *= 2
#---------------------------------------------------------------

'''
Incremento misto
Crie duas variáveis a = 3 e b = 7.
A cada passo, incremente a em 2 e decremente b em 1 até que a seja maior que b.
Mostre o resultado final de cada variável.
'''
a =3
b = 7
while b > a:
    a += 2
    b -=1

print("O valor final de a e b são respectivamente:" ,a,"e",b )
#----------------------------------------------------------------

'''
Saldo bancário
Comece com saldo = 0.
Peça 3 valores de depósitos ao usuário, somando cada um ao saldo.
Mostre o saldo final após todos os depósitos.
'''
saldo = 0
for s in range(1, 4):
    d = float(input("Insira o valor do depósito: "))
    saldo += d
print("O valor final da conta é:",saldo)
#--------------------------------------------------------------


'''
🧩 BLOCO 2 — Estruturas de Repetição (for e while)
Tabuada
Peça um número inteiro e mostre sua tabuada de 1 a 10 usando o laço for.
'''
n_inteiro = int(input("Digite um número para a tabuada:"))
for tabuada in range(1,11):
    print(f"{n_inteiro} X {tabuada} é: {n_inteiro * tabuada}" )
'''
Soma de 1 a N
Peça um número n e calcule a soma de todos os números de 1 até n usando while.
'''
soman = 0
n = int(input("Digite um número: "))
while n > 0:
    soman += n
    n -= 1
print(soman)

'''
Números pares
Mostre todos os números pares de 1 a 20 usando o laço for e o operador %.
'''
for par in range(1, 21):
    if par % 2 == 0:
        print(par)

'''
Leitura de notas
Peça 5 notas e calcule a média usando um laço for.
Use uma variável acumuladora para somar as notas.
'''
somaNotas = 0
nota = float(input("Digite a nota do aluno."))
for nt in range(1, 6):



    '''
Contagem até parada
Peça ao usuário números repetidamente.
O programa deve parar (usando break) quando o usuário digitar 0.
Mostre quantos números foram digitados.
'''



while True:
    nd = float(input("Digite um número"))
    qtd = len(str(nd))
    if nd == 0:
        break
print("Foram digitados",qtd,"números")


'''
🧩 BLOCO 3 — Contadores e Acumuladores
Contar positivos
Peça 10 números ao usuário e conte quantos deles são positivos.
Mostre o resultado ao final.
'''

qtd_positivo = 0
#Feito com ajuda.
for i in range(1,11):
    n_p = float(input("Digite um número: "))
    if n_p > 0:
        qtd_positivo +=1
print(qtd_positivo)

'''
Soma condicional
Peça 5 números e some apenas os números maiores que 10.
Mostre a soma ao final.
'''
somaN = 0

for i in range(1,6):
    a = float(input("Digite um número:"))
    if a >= 10:
        somaN += a

print("O resultado final da soma é: ",somaN)

'''
Média ponderada
Peça 3 notas e seus respectivos pesos.
Use um acumulador para calcular a média ponderada.
'''
mediap = 0
soma_pesos = 0

for i in range(1,4):
    nota = float(input("Insira sua nota:"))
    peso = int(input("Insira o peso da nota: "))
    mediap += nota * peso
    soma_pesos += peso


print(f'A média ponderada é: {mediap / soma_pesos}')

'''
Soma até limite
Solicite números enquanto a soma total for menor que 100.
Mostre o total final quando o limite for atingido ou ultrapassado.
'''

soma_w = 0
while soma_w < 100:
    w = int(input("Digite um número: "))
    soma_w += w

print("A soma total é:",soma_w)


'''
Maior valor
Peça 5 números e determine qual é o maior entre eles usando uma variável auxiliar para armazenar o maior valor até o momento.
'''
maior_valor = 0
for i in range(1,6):
    v = float(input("Digite um número: "))
    if v > maior_valor:
        maior_valor = v

print("O maior valor é: ",maior_valor)


'''
🧩 BLOCO 4 — Controle de Fluxo com break e continue
Busca de número
Peça 10 números.
Se algum deles for igual a 99, interrompa imediatamente o laço (break) e mostre “Número encontrado”.
'''

for i in range(1,11):
    n = float(input("Digite um número:"))
    if n == 99:
        print("Número encontrado")
        break

'''
Pular negativos
Peça 7 números.
Mostre apenas os números positivos (use continue para ignorar os negativos).
'''

for i in range(1,8):
    n = float(input("Digite um número: "))
    if n > 0:
        print(n)
    else:
        continue

'''
Senha de acesso
Peça ao usuário que digite a senha até que ele acerte (senha correta é “python123”).
Mostre “Acesso permitido” ao acertar.
'''

while True:
    senha = input("Digite a senha:")
    if senha == 'python123':
        print("Acesso permitido")
        break
    else:
        print("Acesso negado! Tente novamente.")
'''
Contagem de tentativas
O usuário deve tentar adivinhar um número secreto entre 1 e 10.
A cada erro, o contador de tentativas aumenta.
Pare o laço quando acertar e mostre o número de tentativas.

Menu interativo
Monte um pequeno menu:
1 - Mostrar mensagem
2 - Somar dois números
3 - Encerrar
Repita até o usuário escolher a opção 3.
Use while True e break para encerrar.


🧩 BLOCO 5 — Desafio Final (Misturando tudo)
Simulador de pontuação
Crie um programa que:

Comece com pontos = 0.

Peça repetidamente ao usuário para digitar a pontuação da rodada.

Some os pontos à pontuação total.

Pare (usando break) se o usuário digitar um valor negativo.

Mostre quantas rodadas foram jogadas e o total de pontos acumulados.

Caixa de supermercado
Crie um programa que:

Peça o preço de cada produto comprado.

Some o valor total.

Pare quando o usuário digitar 0.

Mostre o total e a quantidade de produtos.

Jogo de adivinhação
O computador escolhe um número de 1 a 20.
O usuário deve tentar adivinhar.
A cada tentativa, mostre se o palpite é maior ou menor.
Use um contador para contar as tentativas.
O jogo termina quando o usuário acerta (use break).

Controle de estoque
Peça o estoque inicial de um produto.
A cada venda, reduza o estoque.
O processo termina quando o estoque chega a 0.
Mostre quantas vendas foram feitas.

Gerador de sequência
Peça um número n.
Mostre os n primeiros termos da sequência:
1, 3, 6, 10, 15, ...
(onde cada termo é o anterior + o número da posição).
'''
''' Funções e métodos principais para listas

append() – adiciona um elemento ao final da lista

insert() – insere um elemento em uma posição específica

remove() – remove a primeira ocorrência de um elemento

pop() – remove e retorna o último elemento da lista (ou o elemento em uma posição específica)

len() – retorna o tamanho da lista

sort() – ordena os elementos da lista

reverse() – inverte a ordem dos elementos na lista

index() – retorna o índice da primeira ocorrência de um elemento

count() – conta quantas vezes um elemento aparece na lista

clear() – remove todos os elementos da lista

copy() – cria uma cópia da lista

split() - divide uma string em uma lista baseada em um valor
'''

#LIsta base
numeros = [5 ,2 , 9, 1, 5 , 6]

#append() - adiciona um elemento no final da lista
numeros.append(9)
print("append:", numeros) # [5,2,9,1,5,6,9]

# insert() – insere um elemento em uma posição específica
numeros.insert(2, 7)
print("insert:", numeros) # [5,2,7,9,1,5,6,9]

#remove() - remove a primeira ocorrência de um elemento
numeros.remove(5)
print("remove:", numeros)

# pop() – remove e retorna o último elemento da lista (ou o elemento em uma posição específica)
ultimo = numeros.pop()
print("pop: ", numeros, "! removido: ", ultimo) # [5,2,7,1,5,6] | removido : 9

# len() – retorna o tamanho da lista
print("Len," ,len(numeros))

#sort() – ordena os elementos da lista
numeros.sort()
print("sort:", numeros) # [1,2,5,5,6,7]

numeros.sort(reverse=True) # Ordena de forma crescente ou decrescente.
print("sort (decrescente)", numeros) # [1,6,5,5,2,1]

# reverse() – inverte a ordem dos elementos na lista
numeros.reverse()
print("reverse:", numeros) # [1,2,5,5,6,7]

# index() – retorna o índice da primeira ocorrência de um elemento
print("index de 5:", numeros.index(5)) # 2

# count() – conta quantas vezes um elemento aparece na lista
print("count de 5:", numeros.count(7)) # 1

# copy() – cria uma cópia da lista
copia = numeros.copy()
print("Copia do array",copia)

# clear() – remove todos os elementos da lista
copia.clear()
print("Clear", copia)

# split() - divide uma string em uma lista baseada em um valor
nomes = "Ana,Bruno,Carlos,Diana"
lista_nomes = nomes.split(',') # Divide baseado por virgular
print("split com ; : ", lista_nomes) # ['Ana', 'Bruno', 'Carlos', 'Diana']

texto = "um-dois-três-quatro"
partes = texto.split("-",2) # Dívide por hífen, no máximo 2
print("split com (-) e limite máximo de splits2: ", partes ) # ['um','dois', 'três-quatro']

# join() - junsta os elementos de uma lista em uma única string
palavras = ["Aprender", "Python", "é", "divertido"]
frase = " ".join(palavras) # Junta com espaço
print("join com espaço", frase) # APrender Python é divertido.
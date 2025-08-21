# talvez se eu fizesse uma classe que fosse uma matriz e as funções pudessem usar objetos
# dessa classe ao invés de duas listas ficasse melhor...

def erros(lista_peso, lista_valores):
    if len(lista_peso) != len(lista_valores):
        raise Exception('a lista de valores deve ter a mesma quantidade de termos da lista de frequência')

def somatorio_simples(lista_numerica):
    soma = 0
    for i in lista_numerica:
        soma += i
    return soma

def somatoria_peso(lista_valores, lista_peso):
    erros(lista_valores, lista_peso)
    soma = 0
    i = 0
    while i < len(lista_valores):
        soma += lista_valores[i] * lista_peso[i]
        i+=1
    return soma

def media_simples(lista_valores):
    soma = 0
    for i in lista_valores:
        soma += i
    return soma / len(lista_valores)

def media_peso(lista_valores, lista_peso):
    erros(lista_valores, lista_peso)
    return somatoria_peso(lista_valores, lista_peso) / somatorio_simples(lista_peso)

a = [1, 2, 3, 4, 5]
b = [6, 7, 8, 9, 10]
c = [11, 12, 13, 14]
d = [15.1, 16.2, 17.3, 18.4, 19.5]

print(media_peso(a, b))
print(media_peso(a, d))
print(media_peso(b, d))
print(media_peso(b, a))
print(media_peso(d, a))
print(media_peso(d, b))

print('-' * 40)
print(media_simples(a))
print(media_simples(b))
print(media_simples(c))
print(media_simples(d))
print('-' * 40)
print(media_peso(b, c)) # erros
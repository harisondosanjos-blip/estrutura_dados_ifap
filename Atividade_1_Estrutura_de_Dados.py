
# ==========================================
# ATIVIDADE 1 - ESTRUTURA DE DADOS
# ==========================================

# ------------------------------------------
# 1) Lista com cinco números inteiros
# ------------------------------------------
print("QUESTÃO 1")
lista = []

for i in range(5):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    lista.append(numero)

print("Elementos da lista:", lista)
print("Soma dos valores:", sum(lista))


# ------------------------------------------
# 2) Função recursiva
# ------------------------------------------
print("\nQUESTÃO 2")

def soma_recursiva(n):
    if n == 1:
        return 1
    else:
        return n + soma_recursiva(n - 1)

numero = int(input("Digite um número inteiro positivo: "))
print("Resultado:", soma_recursiva(numero))


# ------------------------------------------
# 3) Vetor
# ------------------------------------------
print("\nQUESTÃO 3")

vetor = [10, 20, 30, 40, 50]

print("a) vetor[0]:", vetor[0])
print("b) vetor[3]:", vetor[3])
print("c) A indexação começa em 0 porque representa a posição inicial na memória.")


# ------------------------------------------
# 4) Matriz
# ------------------------------------------
print("\nQUESTÃO 4")

matriz = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18]
]

print("a) matriz[0][2]:", matriz[0][2])
print("b) matriz[2][1]:", matriz[2][1])
print("c) O primeiro índice representa a linha e o segundo representa a coluna.")


# ------------------------------------------
# 5) Tipos de dados
# ------------------------------------------
print("\nQUESTÃO 5")

x = 15
y = 3.5
z = "Python"
w = False

print("x =", x, "- Tipo:", type(x))
print("y =", y, "- Tipo:", type(y))
print("z =", z, "- Tipo:", type(z))
print("w =", w, "- Tipo:", type(w))


# ------------------------------------------
# 6) Média de três notas
# ------------------------------------------
print("\nQUESTÃO 6")

notas = []

for i in range(3):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)

print("Notas:", notas)
print("Média:", media)


# ------------------------------------------
# 7) Dicionário aluno
# ------------------------------------------
print("\nQUESTÃO 7")

aluno = {
    "Nome": "João Silva",
    "Idade": 18,
    "Curso": "Informática",
    "Média Final": 8.5
}

print("Nome:", aluno["Nome"])
print("Média Final:", aluno["Média Final"])


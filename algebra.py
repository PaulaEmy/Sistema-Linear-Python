def imprimir_matriz(matriz):
    print("\nMatriz:")
    for linha in matriz:
        print(["{:.2f}".format(x) for x in linha])
    print()

n = int(input("Digite o número de variáveis: "))

matriz = []

print(f"Digite os valores da matriz ampliada ({n} linhas e {n+1} colunas):")

for i in range(n):
    linha = list(map(float, input(f"Linha {i+1}: ").split()))
    matriz.append(linha)

print("\nMatriz inicial:")
imprimir_matriz(matriz)

for i in range(n):

    if matriz[i][i] == 0:
        for k in range(i + 1, n):
            if matriz[k][i] != 0:
                matriz[i], matriz[k] = matriz[k], matriz[i]
                break

    if matriz[i][i] == 0:
        continue

    for j in range(i + 1, n):

        fator = matriz[j][i] / matriz[i][i]

        for k in range(i, n + 1):
            matriz[j][k] -= fator * matriz[i][k]

print("Matriz escalonada:")
imprimir_matriz(matriz)

tipo = "SPD" 

for i in range(n):

    zeros = True

    for j in range(n):
        if abs(matriz[i][j]) > 1e-9:
            zeros = False
            break

    if zeros and abs(matriz[i][n]) > 1e-9:
        tipo = "SI"
        break

    if zeros and abs(matriz[i][n]) < 1e-9:
        tipo = "SPI"

print("Classificação do sistema:", tipo)

if tipo == "SPD":

    x = [0] * n

    for i in range(n - 1, -1, -1):

        soma = 0

        for j in range(i + 1, n):
            soma += matriz[i][j] * x[j]

        x[i] = (matriz[i][n] - soma) / matriz[i][i]

    print("\nSolução do sistema:")

    for i in range(n):
        print(f"x{i+1} = {x[i]:.2f}")

elif tipo == "SPI":
    print("\nO sistema possui infinitas soluções.")

else:
    print("\nO sistema não possui solução.")
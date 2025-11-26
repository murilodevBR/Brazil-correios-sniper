
def calcular_dv(base8):
    pesos = [8, 6, 4, 2, 3, 5, 9, 7]
    soma = sum(int(d)*p for d, p in zip(base8, pesos))
    resto = soma % 11
    dv = 11 - resto

    if dv == 10:
        dv = 0
    elif dv == 11:
        dv = 5

    return str(dv)


def montar_codigo(prefixo, base8, sufixo="BR"):
    dv = calcular_dv(base8)
    return f"{prefixo}{base8}{dv}{sufixo}"


def gerar_derivados(prefixo, base_completa, sufixo="BR", quantidade=10):
    base8 = int(base_completa[:-1])  # retira o DV
    derivados = []

    # anteriores
    for i in range(quantidade, 0, -1):
        novo_base = str(base8 - i).zfill(8)
        derivados.append(montar_codigo(prefixo, novo_base, sufixo))

    # atual
    derivados.append(montar_codigo(prefixo, str(base8).zfill(8), sufixo))

    # posteriores
    for i in range(1, quantidade + 1):
        novo_base = str(base8 + i).zfill(8)
        derivados.append(montar_codigo(prefixo, novo_base, sufixo))

    return derivados


codigo = "AB582208649BR"

prefixo = codigo[:2]
base_completa = codigo[2:11]  # inclui base8 + DV
sufixo = codigo[-2:]

lista = gerar_derivados(prefixo, base_completa, sufixo, quantidade=500)

with open("derivados.txt", "w") as arquivo:
    for c in lista:
        arquivo.write(c + "\n")

print("Arquivo derivados.txt criado com sucesso!")
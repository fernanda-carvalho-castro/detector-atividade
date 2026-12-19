import math
import random


def gerar_serie(horas=48, semente=42):
    random.seed(semente)
    serie = []
    for hora in range(horas):
        ritmo = 50 + 15 * math.sin(2 * math.pi * hora / 24)
        ruido = random.uniform(-2, 2)
        valor = ritmo + ruido
        if 40 <= hora <= 42:
            valor -= 25
        serie.append(round(valor, 1))
    return serie


def media(valores):
    return sum(valores) / len(valores)


def desvio_padrao(valores):
    m = media(valores)
    variancia = sum((v - m) ** 2 for v in valores) / len(valores)
    return math.sqrt(variancia)


if __name__ == "__main__":
    dados = gerar_serie()
    print(len(dados))
    print(dados)
    print(media(dados))
    print(desvio_padrao(dados))
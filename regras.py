"""Regras do Náufrago, sem leitura de teclado ou de arquivos."""

import random
from uuid import uuid4


TAMANHO = 5
FROTA = (3, 2, 1)
AGUA = "~"
NAVIO = "N"
ACERTO = "X"
ERRO = "o"


def criar_tabuleiro(tamanho=TAMANHO):
    """Cada linha é uma lista independente para não compartilhar células."""
    return [[AGUA for _ in range(tamanho)] for _ in range(tamanho)]


def posicoes_disponiveis(tabuleiro, tamanho_navio):
    opcoes = []
    for linha in range(TAMANHO):
        for coluna in range(TAMANHO):
            for passo_linha, passo_coluna in [(0, 1), (1, 0)]:
                posicoes = [
                    (linha + i * passo_linha, coluna + i * passo_coluna)
                    for i in range(tamanho_navio)
                ]
                if all(
                    l < TAMANHO and c < TAMANHO and tabuleiro[l][c] == AGUA
                    for l, c in posicoes
                ):
                    opcoes.append(posicoes)
    return opcoes


def posicionar_navios(tabuleiro):
    """Posiciona a frota sem sobreposição e devolve o tabuleiro."""
    for tamanho_navio in FROTA:
        posicoes = random.choice(posicoes_disponiveis(tabuleiro, tamanho_navio))
        for linha, coluna in posicoes:
            tabuleiro[linha][coluna] = NAVIO
    return tabuleiro


def criar_estado(nome):
    tiros = [(l, c) for l in range(TAMANHO) for c in range(TAMANHO)]
    random.shuffle(tiros)
    return {
        "versao": 1,
        "id": str(uuid4()),
        "nome": nome.strip(),
        "jogador": posicionar_navios(criar_tabuleiro()),
        "computador": posicionar_navios(criar_tabuleiro()),
        "tiros_computador": tiros,
        "tiros": 0,
        "acertos": 0,
        "resultado": "em_andamento",
    }


def interpretar_jogada(entrada, tabuleiro):
    """Retorna (ação, erro). Uma ação de tiro é uma tupla (linha, coluna)."""
    entrada = entrada.strip().lower()
    if entrada in ("s", "m"):
        return entrada, ""
    try:
        linha, coluna = map(int, entrada.split())
    except ValueError:
        return None, "Digite dois números separados por espaço, S ou M."
    if not (1 <= linha <= TAMANHO and 1 <= coluna <= TAMANHO):
        return None, f"Linha e coluna devem estar entre 1 e {TAMANHO}."
    linha -= 1
    coluna -= 1
    if tabuleiro[linha][coluna] in (ACERTO, ERRO):
        return None, "Você já atirou nessa posição. Escolha outra."
    return (linha, coluna), ""


def atirar(tabuleiro, linha, coluna):
    acertou = tabuleiro[linha][coluna] == NAVIO
    tabuleiro[linha][coluna] = ACERTO if acertou else ERRO
    return acertou


def perdeu(tabuleiro):
    return not any(NAVIO in linha for linha in tabuleiro)


def jogar_rodada(estado, linha, coluna):
    """Atualiza o estado somente após um tiro válido; retorna os dois resultados."""
    if estado["resultado"] != "em_andamento":
        raise ValueError("Esta partida já terminou.")
    if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
        raise ValueError("Posição fora do tabuleiro.")
    if estado["computador"][linha][coluna] in (ACERTO, ERRO):
        raise ValueError("Tiro repetido.")

    acerto_jogador = atirar(estado["computador"], linha, coluna)
    estado["tiros"] += 1
    estado["acertos"] += int(acerto_jogador)
    resultados = {"acerto_jogador": acerto_jogador, "tiro_computador": None}
    if perdeu(estado["computador"]):
        estado["resultado"] = "vitoria"
        return resultados

    # A lista foi embaralhada no início; pop() impede tiros repetidos.
    l, c = estado["tiros_computador"].pop()
    resultados["tiro_computador"] = (l, c)
    resultados["acerto_computador"] = atirar(estado["jogador"], l, c)
    if perdeu(estado["jogador"]):
        estado["resultado"] = "derrota"
    return resultados


def calcular_pontos(estado):
    """100 por acerto; vencer rende 500 mais 10 por posição não atacada."""
    pontos = estado["acertos"] * 100
    if estado["resultado"] == "vitoria":
        pontos += 500 + (TAMANHO * TAMANHO - estado["tiros"]) * 10
    return pontos


def calcular_precisao(estado):
    if estado["tiros"] == 0:
        return 0.0
    return round(100.0 * estado["acertos"] / estado["tiros"], 1)


def validar_estado(estado):
    """Rejeita saves incompletos ou incoerentes antes de iniciar a partida."""
    if not isinstance(estado, dict):
        return False
    if estado.get("versao") != 1 or estado.get("resultado") != "em_andamento":
        return False
    for campo in ("id", "nome"):
        if not isinstance(estado.get(campo), str) or not estado[campo].strip():
            return False
    for campo in ("tiros", "acertos"):
        if type(estado.get(campo)) is not int or estado[campo] < 0:
            return False
    for campo in ("jogador", "computador"):
        tabuleiro = estado.get(campo)
        if not isinstance(tabuleiro, list) or len(tabuleiro) != TAMANHO:
            return False
        for linha in tabuleiro:
            if not isinstance(linha, list) or len(linha) != TAMANHO:
                return False
            if any(c not in (AGUA, NAVIO, ACERTO, ERRO) for c in linha):
                return False
        partes = sum(l.count(NAVIO) + l.count(ACERTO) for l in tabuleiro)
        tiros = sum(l.count(ACERTO) + l.count(ERRO) for l in tabuleiro)
        if partes != sum(FROTA) or perdeu(tabuleiro) or tiros != estado["tiros"]:
            return False
    if sum(l.count(ACERTO) for l in estado["computador"]) != estado["acertos"]:
        return False

    tiros_restantes = estado.get("tiros_computador")
    if not isinstance(tiros_restantes, list):
        return False
    for posicao in tiros_restantes:
        if not isinstance(posicao, (list, tuple)) or len(posicao) != 2:
            return False
        if any(type(n) is not int or not 0 <= n < TAMANHO for n in posicao):
            return False
    esperados = [
        (l, c) for l in range(TAMANHO) for c in range(TAMANHO)
        if estado["jogador"][l][c] in (AGUA, NAVIO)
    ]
    return sorted(tuple(p) for p in tiros_restantes) == sorted(esperados)

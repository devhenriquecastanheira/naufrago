"""Arquivos do jogo. Cada operação devolve seu resultado e uma mensagem de erro."""

import csv
import json
import math
from datetime import datetime
from pathlib import Path

from regras import calcular_pontos, calcular_precisao, validar_estado


PASTA_DADOS = Path(__file__).resolve().parent / "dados"
CAMPOS_RANKING = ["id", "nome", "pontos", "resultado", "tiros", "precisao", "data"]


def salvar_jogo(estado, pasta=PASTA_DADOS):
    if not validar_estado(estado):
        return False, "Não é possível salvar: estado da partida inválido."
    try:
        pasta.mkdir(parents=True, exist_ok=True)
        temporario = pasta / "save.tmp"
        with temporario.open("w", encoding="utf-8") as arquivo:
            json.dump(estado, arquivo, ensure_ascii=False, indent=2)
        # O save anterior só é substituído depois de escrever o novo por completo.
        temporario.replace(pasta / "save.json")
        return True, ""
    except (OSError, ValueError, TypeError) as erro:
        return False, f"Não foi possível salvar a partida: {erro}"


def carregar_jogo(pasta=PASTA_DADOS):
    try:
        with (pasta / "save.json").open(encoding="utf-8") as arquivo:
            estado = json.load(arquivo)
        if not validar_estado(estado):
            return None, "O save contém dados inválidos ou uma versão incompatível."
        return estado, ""
    except FileNotFoundError:
        return None, "Nenhuma partida salva. Comece um novo jogo."
    except (OSError, ValueError, RecursionError) as erro:
        return None, f"Não foi possível carregar a partida: {erro}"


def ler_ranking(pasta=PASTA_DADOS):
    try:
        with (pasta / "ranking.csv").open(newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            if leitor.fieldnames != CAMPOS_RANKING:
                return [], "O cabeçalho do ranking é inválido."
            registros = []
            for linha in leitor:
                if None in linha or any(linha[c] is None for c in CAMPOS_RANKING):
                    raise ValueError("linha incompleta no ranking")
                linha["pontos"] = int(linha["pontos"])
                linha["tiros"] = int(linha["tiros"])
                linha["precisao"] = float(linha["precisao"])
                if (linha["pontos"] < 0 or not 1 <= linha["tiros"] <= 25
                        or not math.isfinite(linha["precisao"])
                        or not 0 <= linha["precisao"] <= 100
                        or linha["resultado"] not in ("vitoria", "derrota")):
                    raise ValueError("valores inválidos no ranking")
                registros.append(linha)
        registros.sort(key=lambda item: (-item["pontos"], item["tiros"], item["data"]))
        return registros, ""
    except FileNotFoundError:
        return [], ""
    except (OSError, ValueError, csv.Error) as erro:
        return [], f"Não foi possível ler o ranking: {erro}"


def registrar_resultado(estado, pasta=PASTA_DADOS):
    if estado["resultado"] not in ("vitoria", "derrota"):
        return False, "Somente partidas concluídas entram no ranking."
    ranking, erro = ler_ranking(pasta)
    if erro:
        return False, erro
    if any(item["id"] == estado["id"] for item in ranking):
        return True, ""  # Carregar o mesmo save não duplica o resultado.
    registro = {
        "id": estado["id"],
        "nome": estado["nome"],
        "pontos": str(calcular_pontos(estado)),
        "resultado": estado["resultado"],
        "tiros": str(estado["tiros"]),
        "precisao": str(calcular_precisao(estado)),
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    try:
        pasta.mkdir(parents=True, exist_ok=True)
        caminho = pasta / "ranking.csv"
        novo_arquivo = not caminho.exists()
        with caminho.open("a", newline="", encoding="utf-8") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_RANKING)
            if novo_arquivo:
                escritor.writeheader()
            escritor.writerow(registro)
        return True, ""
    except (OSError, ValueError, csv.Error) as erro:
        return False, f"Não foi possível registrar o resultado: {erro}"


def ler_regras(pasta=PASTA_DADOS):
    try:
        return (pasta / "regras.txt").read_text(encoding="utf-8"), ""
    except (OSError, UnicodeError) as erro:
        return "", f"Não foi possível ler as regras: {erro}"

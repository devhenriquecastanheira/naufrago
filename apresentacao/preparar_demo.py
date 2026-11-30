"""Prepara duas cópias de demonstração sem alterar os dados do jogo principal."""

import csv
import json
from pathlib import Path
import random
import shutil
import sys

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from regras import NAVIO, criar_estado, jogar_rodada, validar_estado
from persistencia import CAMPOS_RANKING


def preparar():
    for nome in ("demo_jogadas", "demo_final"):
        destino = RAIZ / "apresentacao" / nome
        (destino / "dados").mkdir(parents=True, exist_ok=True)
        for arquivo in ("main.py", "regras.py", "interface.py", "persistencia.py"):
            shutil.copy2(RAIZ / arquivo, destino / arquivo)
        shutil.copy2(RAIZ / "dados/regras.txt", destino / "dados/regras.txt")
        with (destino / "dados/ranking.csv").open("w", newline="", encoding="utf-8") as arquivo:
            csv.writer(arquivo).writerow(CAMPOS_RANKING)

    random.seed(42)
    estado = criar_estado("Dupla Náufrago")
    navios = [(l, c) for l in range(5) for c in range(5)
              if estado["computador"][l][c] == NAVIO]
    for linha, coluna in navios[:-1]:
        jogar_rodada(estado, linha, coluna)
    assert validar_estado(estado)
    caminho = RAIZ / "apresentacao/demo_final/dados/save.json"
    caminho.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")
    linha, coluna = navios[-1]
    print("Demonstrações prontas. Os rankings das cópias foram reiniciados.")
    print("Na cópia demo_final, escolha 2 para carregar.")
    print(f"Último tiro para vencer: {linha + 1} {coluna + 1}")
    print("Não execute este preparo durante a apresentação.")


if __name__ == "__main__":
    preparar()

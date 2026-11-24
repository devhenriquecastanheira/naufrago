"""Ponto de entrada: execute python main.py."""

from interface import (
    ler_nome, ler_opcao, mostrar_menu, mostrar_partida, mostrar_ranking,
    mostrar_resultados, preparar_terminal,
)
from persistencia import (
    carregar_jogo, ler_ranking, ler_regras, registrar_resultado, salvar_jogo,
)
from regras import calcular_pontos, criar_estado, interpretar_jogada, jogar_rodada


def jogar(estado):
    while estado["resultado"] == "em_andamento":
        mostrar_partida(estado)
        entrada = input("\nLinha e coluna (ex.: 2 4) | S salvar | M voltar ao menu: ")
        acao, erro = interpretar_jogada(entrada, estado["computador"])
        if erro:
            print(erro)
        elif acao == "s":
            sucesso, erro = salvar_jogo(estado)
            print("Partida salva em dados/save.json." if sucesso else erro)
        elif acao == "m":
            opcao = ler_opcao("Voltar sem salvar agora? (s/n): ", ("s", "n"))
            if opcao == "s":
                return
        else:
            resultados = jogar_rodada(estado, *acao)
            mostrar_resultados(resultados)

    mostrar_partida(estado, revelar=True)
    print("\nVocê venceu!" if estado["resultado"] == "vitoria" else "\nO computador venceu!")
    print(f"Pontuação final: {calcular_pontos(estado)}")
    sucesso, erro = registrar_resultado(estado)
    # Uma falha de disco permite tentar novamente sem jogar a partida outra vez.
    while not sucesso:
        print(erro)
        if ler_opcao("Tentar registrar no ranking novamente? (s/n): ", ("s", "n")) == "n":
            break
        sucesso, erro = registrar_resultado(estado)
    if sucesso:
        print("Resultado registrado no ranking (uma vez por partida).")


def main():
    preparar_terminal()
    print("Frotas de 3, 2 e 1 casas, sorteadas em tabuleiros 5 x 5.")
    print("Acerte as 6 partes dos navios adversários antes do computador.")
    print("Há um único espaço de save; salvar substitui a partida salva anteriormente.")
    try:
        while True:
            opcao = mostrar_menu()
            if opcao == "1":
                jogar(criar_estado(ler_nome()))
            elif opcao == "2":
                estado, erro = carregar_jogo()
                if erro:
                    print(erro)
                else:
                    jogar(estado)
            elif opcao == "3":
                ranking, erro = ler_ranking()
                if erro:
                    print(erro)
                else:
                    mostrar_ranking(ranking)
            elif opcao == "4":
                print("Até a próxima!")
                break
            else:
                regras, erro = ler_regras()
                print(erro if erro else regras)
    except (KeyboardInterrupt, EOFError):
        print("\nJogo encerrado. O progresso desde o último save não foi salvo.")


if __name__ == "__main__":
    main()

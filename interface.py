"""Menus, leitura de teclado e cores do terminal."""

from colorama import Fore, Style, just_fix_windows_console

from regras import ACERTO, AGUA, ERRO, NAVIO, TAMANHO, calcular_precisao


def preparar_terminal():
    just_fix_windows_console()


def colorir(texto, cor=""):
    return cor + texto + Style.RESET_ALL


def ler_opcao(mensagem, opcoes):
    while True:
        opcao = input(mensagem).strip().lower()
        if opcao in opcoes:
            return opcao
        print("Opção inválida. Tente novamente.")


def ler_nome():
    while True:
        nome = " ".join(input("Nome do jogador: ").split())
        if 1 <= len(nome) <= 30 and nome.isprintable():
            return nome
        print("Use um nome com 1 a 30 caracteres visíveis.")


def mostrar_menu():
    print(colorir("\n=== NÁUFRAGO ===", Fore.CYAN))
    print("1 - Novo jogo\n2 - Carregar jogo\n3 - Ranking\n4 - Sair\n5 - Regras")
    return ler_opcao("Escolha: ", ("1", "2", "3", "4", "5"))


def mostrar_tabuleiro(tabuleiro, ocultar_navios=False):
    cores = {AGUA: Fore.BLUE, NAVIO: Fore.GREEN, ACERTO: Fore.RED, ERRO: Fore.YELLOW}
    print("    " + " ".join(str(n) for n in range(1, TAMANHO + 1)))
    for numero, linha in enumerate(tabuleiro, start=1):
        simbolos = [AGUA if ocultar_navios and c == NAVIO else c for c in linha]
        print(f"{numero:2}  " + " ".join(colorir(c, cores[c]) for c in simbolos))


def mostrar_partida(estado, revelar=False):
    print(f"\nJogador: {estado['nome']} | Tiros: {estado['tiros']} | "
          f"Acertos: {estado['acertos']} | Precisão: {calcular_precisao(estado):.1f}%")
    print("\nSEU TABULEIRO")
    mostrar_tabuleiro(estado["jogador"])
    print("\nTABULEIRO DO COMPUTADOR")
    mostrar_tabuleiro(estado["computador"], ocultar_navios=not revelar)
    print("\n~ água | N navio | X acerto | o tiro na água")


def mostrar_resultados(resultados):
    print("Você acertou um navio!" if resultados["acerto_jogador"] else "Seu tiro caiu na água.")
    if resultados["tiro_computador"] is not None:
        linha, coluna = resultados["tiro_computador"]
        print(f"O computador atirou em {linha + 1} {coluna + 1}.")
        print("Ele acertou seu navio!" if resultados["acerto_computador"] else "O tiro dele caiu na água.")


def mostrar_ranking(registros):
    print("\n=== RANKING (10 MELHORES) ===")
    if not registros:
        print("Ainda não há partidas registradas.")
    for posicao, item in enumerate(registros[:10], start=1):
        resultado = "Vitória" if item["resultado"] == "vitoria" else "Derrota"
        print(f"{posicao:2}. {item['nome']} | {item['pontos']} pontos | {resultado} | "
              f"{item['tiros']} tiros | {item['precisao']:.1f}% | {item['data']}")

"""Testes de regras, persistência e fluxo completo; não alteram os dados reais."""

import copy
import csv
import io
import json
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import main
import persistencia as arquivos
import regras as jogo


class TesteRegras(unittest.TestCase):
    def test_frotas_e_partidas_completas(self):
        resultados = set()
        for seed in range(100):
            jogo.random.seed(seed)
            estado = jogo.criar_estado("Henrique")
            for l in range(5):
                for c in range(5):
                    if estado["resultado"] == "em_andamento":
                        self.assertTrue(jogo.validar_estado(estado))
                        jogo.jogar_rodada(estado, l, c)
            resultados.add(estado["resultado"])
            self.assertLessEqual(estado["tiros"], 25)
        self.assertEqual(resultados, {"vitoria", "derrota"})

    def test_validacao_de_entrada_e_repeticao(self):
        tabuleiro = jogo.criar_tabuleiro()
        tabuleiro[0][0] = jogo.ACERTO
        for entrada in ["", "abc", "1", "1 2 3", "0 1", "6 2", "-1 2", "1 1"]:
            with self.subTest(entrada=entrada):
                acao, erro = jogo.interpretar_jogada(entrada, tabuleiro)
                self.assertIsNone(acao)
                self.assertTrue(erro)
        self.assertEqual(jogo.interpretar_jogada(" 2 4 ", tabuleiro), ((1, 3), ""))
        self.assertEqual(jogo.interpretar_jogada(" S ", tabuleiro), ("s", ""))

    def test_tiro_repetido_nao_altera_estado(self):
        estado = jogo.criar_estado("Henrique")
        jogo.jogar_rodada(estado, 0, 0)
        antes = copy.deepcopy(estado)
        with self.assertRaises(ValueError):
            jogo.jogar_rodada(estado, 0, 0)
        self.assertEqual(estado, antes)

    def test_vitoria_sem_tiro_extra_e_pontuacao(self):
        estado = jogo.criar_estado("Henrique")
        navios = [(l, c) for l in range(5) for c in range(5)
                  if estado["computador"][l][c] == jogo.NAVIO]
        for l, c in navios:
            resultado = jogo.jogar_rodada(estado, l, c)
        self.assertEqual(estado["resultado"], "vitoria")
        self.assertIsNone(resultado["tiro_computador"])
        self.assertEqual(len(estado["tiros_computador"]), 20)
        self.assertEqual(jogo.calcular_pontos(estado), 1290)
        self.assertEqual(jogo.calcular_precisao(estado), 100.0)

    def test_tabuleiros_independentes_e_precisao_inicial(self):
        tabuleiro = jogo.criar_tabuleiro()
        tabuleiro[0][0] = jogo.NAVIO
        self.assertEqual(tabuleiro[1][0], jogo.AGUA)
        self.assertEqual(jogo.calcular_precisao(jogo.criar_estado("A")), 0.0)

    def test_ocultacao_dos_navios(self):
        tabuleiro = jogo.criar_tabuleiro()
        tabuleiro[0][0] = jogo.NAVIO
        tabuleiro[1][1] = jogo.ACERTO
        with redirect_stdout(io.StringIO()) as saida:
            main.mostrar_partida({**jogo.criar_estado("A"), "computador": tabuleiro})
        adversario = saida.getvalue().split("TABULEIRO DO COMPUTADOR")[1].split("~ água")[0]
        self.assertNotIn(jogo.NAVIO, adversario)
        self.assertIn(jogo.ACERTO, adversario)


class TesteArquivos(unittest.TestCase):
    def setUp(self):
        self.temporario = TemporaryDirectory()
        self.addCleanup(self.temporario.cleanup)
        self.pasta = Path(self.temporario.name)
        self.estado = jogo.criar_estado("Henrique, Capitão")

    def test_salvar_carregar_preserva_proximo_turno(self):
        jogo.jogar_rodada(self.estado, 0, 0)
        self.assertEqual(arquivos.salvar_jogo(self.estado, self.pasta), (True, ""))
        carregado, erro = arquivos.carregar_jogo(self.pasta)
        self.assertFalse(erro)
        self.assertEqual(json.dumps(self.estado), json.dumps(carregado))
        self.assertEqual(jogo.jogar_rodada(self.estado, 0, 1), jogo.jogar_rodada(carregado, 0, 1))

    def test_save_ausente_corrompido_e_incompativel(self):
        self.assertIsNone(arquivos.carregar_jogo(self.pasta)[0])
        for conteudo in ['{', '[]', '{}', '{"versao": 99}', '\ufffd']:
            (self.pasta / "save.json").write_text(conteudo, encoding="utf-8")
            estado, erro = arquivos.carregar_jogo(self.pasta)
            self.assertIsNone(estado)
            self.assertTrue(erro)

    def test_rejeita_save_incoerente(self):
        for campo, valor in [("tiros", 3), ("acertos", 99), ("tiros_computador", [[0, 0]]),
                             ("jogador", [["N"]]), ("nome", "")]:
            estado = copy.deepcopy(self.estado)
            estado[campo] = valor
            self.assertFalse(jogo.validar_estado(estado))

    def test_falha_de_gravacao_preserva_save_anterior(self):
        arquivos.salvar_jogo(self.estado, self.pasta)
        antes = (self.pasta / "save.json").read_bytes()
        with patch.object(Path, "replace", side_effect=PermissionError("Sem permissão")):
            sucesso, erro = arquivos.salvar_jogo(jogo.criar_estado("Outro"), self.pasta)
        self.assertFalse(sucesso)
        self.assertTrue(erro)
        self.assertEqual((self.pasta / "save.json").read_bytes(), antes)

    def test_ranking_acentos_virgula_e_duplicacao(self):
        self.estado.update(resultado="vitoria", acertos=6, tiros=12)
        self.assertTrue(arquivos.registrar_resultado(self.estado, self.pasta)[0])
        self.assertTrue(arquivos.registrar_resultado(self.estado, self.pasta)[0])
        ranking, erro = arquivos.ler_ranking(self.pasta)
        self.assertFalse(erro)
        self.assertEqual(len(ranking), 1)
        self.assertEqual(ranking[0]["nome"], "Henrique, Capitão")
        self.assertEqual(ranking[0]["precisao"], 50.0)
        self.assertEqual(ranking[0]["pontos"], 1230)

    def test_ranking_ordem_e_arquivo_invalido(self):
        for nome, tiros, acertos, resultado in [("B", 15, 6, "vitoria"), ("C", 20, 3, "derrota"),
                                                ("A", 10, 6, "vitoria")]:
            estado = jogo.criar_estado(nome)
            estado.update(tiros=tiros, acertos=acertos, resultado=resultado)
            self.assertTrue(arquivos.registrar_resultado(estado, self.pasta)[0])
        self.assertEqual([r["nome"] for r in arquivos.ler_ranking(self.pasta)[0]], ["A", "B", "C"])
        (self.pasta / "ranking.csv").write_text("cabecalho errado\n", encoding="utf-8")
        self.assertTrue(arquivos.ler_ranking(self.pasta)[1])
        self.assertFalse(arquivos.registrar_resultado(estado, self.pasta)[0])

    def test_erros_de_leitura_e_txt(self):
        with patch.object(Path, "open", side_effect=PermissionError("Sem permissão")):
            self.assertTrue(arquivos.carregar_jogo(self.pasta)[1])
            self.assertTrue(arquivos.ler_ranking(self.pasta)[1])
            self.assertTrue(arquivos.ler_regras(self.pasta)[1])
        (self.pasta / "regras.txt").write_text("Regras de teste", encoding="utf-8")
        self.assertEqual(arquivos.ler_regras(self.pasta), ("Regras de teste", ""))

    def test_menu_salvar_voltar_carregar_e_vencer(self):
        estado = self.estado
        tiros = [f"{l + 1} {c + 1}" for l in range(5) for c in range(5)
                 if estado["computador"][l][c] == jogo.NAVIO]
        entradas = ["x", "1", "", "Henrique", "abc", "s", "m", "s", "2"] + tiros + ["3", "4"]
        with patch("builtins.input", side_effect=entradas), \
                patch("main.criar_estado", return_value=estado), \
                patch("main.salvar_jogo", side_effect=lambda e: arquivos.salvar_jogo(e, self.pasta)), \
                patch("main.carregar_jogo", side_effect=lambda: arquivos.carregar_jogo(self.pasta)), \
                patch("main.registrar_resultado", side_effect=lambda e: arquivos.registrar_resultado(e, self.pasta)), \
                patch("main.ler_ranking", side_effect=lambda: arquivos.ler_ranking(self.pasta)), \
                redirect_stdout(io.StringIO()) as saida:
            main.main()
        texto = saida.getvalue()
        for esperado in ["Opção inválida", "Partida salva", "Você venceu!", "1290 pontos", "Até a próxima!"]:
            self.assertIn(esperado, texto)
        self.assertEqual(len(arquivos.ler_ranking(self.pasta)[0]), 1)


if __name__ == "__main__":
    unittest.main()

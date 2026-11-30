# Náufrago

Jogo de batalha naval para terminal em Python para Laboratório de Programação,
Trabalho Prático 3, turma de segunda. Entrega prevista: 30/11/2026.

Autores: **Henrique Cesar da Silva Castanheira** e **Fábio Barbosa Freitas**.

Na apresentação, Fábio apresenta o jogo e faz a demonstração de 00:00 a 05:00.
Henrique explica o código, os arquivos e os testes de 05:00 a 10:00.
Há somente uma troca de apresentador.

## Instalar e jogar

Requisito: Python 3.10 ou superior. Testado localmente com Python 3.14 no Windows.
Extraia o ZIP antes de executar. Abra um terminal na pasta `naufrago`.

Instalação simples:

```powershell
py -m pip install -r requirements.txt
py main.py
```

No Linux/macOS, use `python3` no lugar de `py`. O comando `python main.py`
também funciona quando `python` aponta para a instalação usada acima.

Para manter a dependência em um ambiente virtual no Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

A biblioteca externa é Colorama 0.4.6, usada nas cores do terminal. Os símbolos
continuam distinguindo acertos, água e navios mesmo em terminais sem cores.
O comando antigo `py batalha_naval.py` é um atalho para o mesmo programa.

## Regras e comandos

- Cada lado possui um tabuleiro 5 × 5 e três navios de 3, 2 e 1 casas.
- Os navios são sorteados na horizontal ou vertical, podem se encostar e não
  se sobrepõem. Não há posicionamento manual.
- Você começa e cada lado dá um tiro por rodada, mesmo se acertar.
- Digite linha e coluna de 1 a 5, como `2 4`. Entradas inválidas ou tiros
  repetidos não gastam sua vez.
- O computador atira aleatoriamente sem repetir posições ou consultar sua frota.
- Vence quem acertar as seis partes da frota inimiga primeiro. Ao vencer, o
  adversário não recebe um tiro extra.
- Durante a partida: `S` salva; `M` volta ao menu após confirmação.
- `Ctrl+C` encerra o programa sem salvar as alterações desde o último save.

Menu: **1** novo jogo, **2** carregar, **3** ranking, **4** sair, **5** regras.
Legenda: `~` água, `N` navio, `X` acerto, `o` tiro na água.

## Pontuação e arquivos

Cada acerto vale 100 pontos. A vitória acrescenta 500 pontos e mais 10 por
posição não atacada: `100 * acertos + 500 + 10 * (25 - tiros)`.
Na derrota, a pontuação é somente `100 * acertos`.
A precisão é `100 * acertos / tiros` (0% antes do primeiro tiro).

O ranking mostra os dez melhores resultados: mais pontos, depois menos tiros,
depois data mais antiga. Cada partida tem um identificador; carregar o mesmo
save e terminar novamente não duplica o registro nem altera o primeiro resultado.

- `dados/save.json`: criado ao salvar; contém tabuleiros, jogador, contadores,
  identificador, versão e ordem dos próximos tiros do computador.
- `dados/ranking.csv`: criado ao concluir a primeira partida; recebe os resultados.
  O repositório inclui `dados/ranking.csv.example` com o cabeçalho de referência.
- `dados/regras.txt`: regras consultadas pela opção 5 do menu.

Há **um único espaço de save**. Salvar substitui o anterior. Iniciar uma partida
nova não apaga o save. O save permanece disponível após terminar uma partida.
Os arquivos ficam na pasta do programa, independentemente da pasta usada para
executar o comando. Arquivos ausentes, inválidos ou sem permissão geram mensagens;
um save inválido não é carregado. Se o ranking falhar ao gravar, é possível tentar
novamente. Não há serviço online, banco de dados ou coleta de informações.

## Organização e conteúdo da disciplina

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Menu principal, rodadas e resultado final |
| `regras.py` | Tabuleiros, frota, tiros, pontuação e validação do save |
| `interface.py` | Entrada do jogador, tabuleiros, ranking e cores |
| `persistencia.py` | JSON, CSV e TXT com tratamento de erros |
| `batalha_naval.py` | Atalho de compatibilidade para iniciar o jogo |
| `tests/test_jogo.py` | Testes automáticos, com arquivos temporários |
| `GDD.docx` e `GDD.pdf` | Documento do jogo no modelo da disciplina |

| Requisito | Onde encontrar |
| --- | --- |
| Tipos e conversões `int`, `float`, `str` | Coordenadas e acertos em `regras.py`; ranking em `persistencia.py` |
| `if/elif/else`, `while` e `for` | Menu e rodada em `main.py`; tabuleiros em `regras.py` |
| Entrada validada e f-strings | `interpretar_jogada`, `ler_opcao`, `ler_nome`, `mostrar_partida` |
| Métodos de string | `strip`, `lower`, `split`, `join`, `isprintable` |
| 6+ funções com parâmetros e retorno | `criar_tabuleiro`, `posicoes_disponiveis`, `posicionar_navios`, `criar_estado`, `interpretar_jogada`, `atirar`, `perdeu`, `calcular_pontos` |
| Parâmetro com padrão | `criar_tabuleiro(tamanho=TAMANHO)` |
| Lista, tupla e dicionário | Tabuleiros; coordenadas e frota; dicionário `estado` |
| List comprehension | Criação dos tabuleiros e da lista de tiros |
| 3+ módulos próprios | `main`, `regras`, `interface`, `persistencia` |
| 2+ módulos padrão | `random`, `uuid`, `json`, `csv`, `datetime`, `pathlib`, `math` |
| Arquivos e `try/except` | Funções de `persistencia.py` |
| Biblioteca externa | `colorama` em `interface.py` e `requirements.txt` |

## Testes

```powershell
py -m unittest discover -s tests -v
```

Se usar o ambiente virtual, substitua `py` por `.\.venv\Scripts\python.exe`.
Os 14 testes incluem 100 partidas completas simuladas, vitória e derrota,
entradas inválidas, tiro repetido, ocultação da frota, salvamento e retomada,
saves corrompidos, falhas de disco, pontuação, ordenação e duplicação do ranking.
Há também um fluxo integrado: novo jogo, salvar, menu, carregar, vencer e ranking.
Os testes não modificam seus arquivos de dados.

## Preparação para apresentar

O roteiro completo está em `apresentacao/ROTEIRO.docx` e na versão de consulta
`apresentacao/ROTEIRO.md`. Ele acompanha dez slides e distribui 5 minutos para
Fábio primeiro e 5 para Henrique depois, incluindo uma demonstração simples.

Consulte `apresentacao/PREPARACAO.md` para os comandos. A demonstração usa
apenas `py main.py`, em uma janela do terminal: iniciar, atirar, salvar e carregar.
Não é preciso preparar uma partida ou jogar até o fim.

Os slides editáveis foram criados no artefato da conversa do Codex. Antes da aula,
exporte a apresentação como PowerPoint pelo visualizador e teste no computador
que será usado. As falas e orientações também estão nas notas de cada slide.

Para começar a estudar, leia `estudo/GUIA_SIMPLES.docx` ou
`estudo/GUIA_SIMPLES.md`: explicações curtas das 27 funções, exemplos de jogadas
e frases para treinar a apresentação. Para consultar todas as linhas e os testes
em detalhe, use `estudo/GUIA_DO_CODIGO.docx` ou `estudo/GUIA_DO_CODIGO.md`.

## Entrega

O pacote essencial `trabalho3_naufrago.zip` contém os quatro módulos do jogo,
`requirements.txt`, `dados/regras.txt` e `README.txt` com instruções de execução.
O save e o ranking são criados durante o uso. GDD, slides, roteiro, guia de estudo,
testes, ambiente virtual e partidas pessoais ficam fora desse ZIP.

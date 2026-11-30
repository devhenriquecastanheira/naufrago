# Apresentação do Náufrago

**00:00 a 05:00 — Fábio:** jogo, regras e demonstração (slides 1 a 5).

**05:00 a 10:00 — Henrique:** código, arquivos e testes (slides 6 a 10).

Há somente uma passagem de fala, ao final do slide 5.

## Antes de começar

1. Exporte os slides pelo visualizador e teste a apresentação.
2. Abra uma única janela do terminal na pasta do jogo.
3. Execute `py main.py` e deixe o menu pronto.

Se usar o ambiente virtual, execute `.\.venv\Scripts\python.exe main.py`.
Em outro computador, instale antes a dependência com
`py -m pip install -r requirements.txt`.

Não é necessário executar scripts de preparação ou montar uma partida.

## Demonstração de Fábio — slide 4

Use o mesmo terminal durante toda a demonstração.

| Passo | Digite | O que mostrar |
| --- | --- | --- |
| 1 | `1`, depois `Dupla Naufrago` | Novo jogo e os dois tabuleiros |
| 2 | `2 4` | Resultado do tiro e resposta do computador |
| 3 | `2 4` novamente | O jogo recusa um tiro repetido |
| 4 | `S` | Mensagem de partida salva |
| 5 | `M`, depois `s` | Retorno ao menu |
| 6 | `2` | Mesmos tabuleiros e contador ao carregar |
| 7 | `M`, depois `s`, depois `4` | Encerrar e voltar aos slides |

O tiro pode acertar ou cair na água: descreva o que aparecer.
Não é necessário vencer ou concluir a partida. A pontuação e o ranking serão
explicados no slide 5. Como há um único espaço de save, salvar nesta
demonstração substitui a partida anteriormente salva.

## Ensaio

- O slide 4 tem dois minutos, incluindo fala e comandos. Reserve cerca de um
  minuto para digitar e mostrar os resultados.
- Fábio entrega a fala em 05:00; Henrique continua até 10:00.
- Usem cronômetro e ajustem as pausas ao ritmo de vocês. Perguntas ficam depois.
- Henrique explica pelos diagramas dos slides, sem precisar abrir editor,
  outro terminal ou executar os testes durante a fala.
- Se o terminal falhar, expliquem a sequência pelo slide 4 e sigam adiante.
- Ambos devem compreender o código para responder às perguntas.

## Perguntas para treinar

**Por que o computador não repete tiros?** Cada coordenada sai da lista com `pop()`.

**O que o JSON salva?** Tabuleiros, contadores e próximos tiros, entre outros dados do estado.

**Para que serve o CSV?** Para registrar o ranking, uma vez por identificador de partida.

**Qual biblioteca externa é usada?** Colorama, para as cores no terminal.

**O que acontece com uma entrada inválida?** O jogo pede outra entrada sem gastar a vez.

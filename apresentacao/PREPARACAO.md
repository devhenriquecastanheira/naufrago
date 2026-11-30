# Preparação da apresentação do Náufrago

Apresentadores: Henrique Cesar da Silva Castanheira e Fábio Barbosa Freitas.
Duração planejada: 10 minutos, 5 minutos para cada um. Perguntas ficam depois.

## Antes da aula

1. Exporte os slides do visualizador como PowerPoint e teste no computador da sala.
2. Instale a dependência do jogo: `py -m pip install -r requirements.txt`.
3. Na pasta principal, execute `py apresentacao/preparar_demo.py`.
4. Abra dois terminais na pasta principal e execute, um comando em cada terminal:

```powershell
py apresentacao/demo_jogadas/main.py
py apresentacao/demo_final/main.py
```

Se usar o ambiente virtual do projeto, substitua `py` por
`.\.venv\Scripts\python.exe` em todos os comandos.

O preparo cria duas cópias do jogo e reinicia apenas o ranking dessas cópias.
Ele cria um save de exemplo na segunda cópia. Seus arquivos na pasta `dados/`
do projeto principal não são alterados. Rode o preparo antes de cada ensaio,
não durante a apresentação. No primeiro terminal, sempre escolha Novo jogo.

## Comandos da demonstração

| Momento | Quem | Terminal | Comandos, um por vez |
| --- | --- | --- | --- |
| Slide 3, 01:30 | Henrique | demo_jogadas | `1`, `Dupla Náufrago`, `2 4`, `2 4`, `0 1` |
| Slide 4, 02:40 | Fábio | mesmo terminal | `S`, `M`, `s`, `2` |
| Slide 5, 04:10 | Henrique | demo_final | `2`, `5 4`, `3` |

As duas últimas entradas do slide 3 são erros propositais: uma coordenada repetida
e outra fora do tabuleiro. Elas não gastam a vez. A primeira jogada pode resultar
em água ou acerto; descreva o resultado que aparecer, sem prometer um dos dois.

No slide 4, mostre que o contador de tiros e os tabuleiros permanecem iguais ao
carregar. Se quiser abrir o JSON, use
`apresentacao/demo_jogadas/dados/save.json`, e não o save da segunda cópia.

No slide 5, diga explicitamente que está abrindo outra partida de exemplo,
preparada perto da vitória. Ela tem cinco acertos em cinco tiros. O tiro `5 4`
gera o sexto acerto, a vitória, precisão de 100% e 1.290 pontos.

## Ensaio e contingência

- Usem um cronômetro. Os intervalos do roteiro incluem as ações no computador.
- Treinem as passagens de fala. A alternância acontece a cada slide.
- Se estiverem atrasados, deixem de abrir o JSON e expliquem seu conteúdo pelo slide.
- Se o terminal falhar, usem os exemplos dos slides 3 a 5 e expliquem a limitação.
  Não apresentem uma ilustração como se fosse uma execução ao vivo.
- Ambos devem compreender o código inteiro. A divisão de falas não limita as
  perguntas que o professor pode fazer a cada integrante.
- O tempo real depende do ritmo. Ajustem as pausas no ensaio para terminar em 10:00.

## Perguntas para treinar

**Por que salvar os próximos tiros do computador?** Para retomar a mesma
sequência, sem um novo sorteio ao carregar.

**Por que o tabuleiro é uma lista de listas?** Para representar linhas e colunas
e acessar cada casa por dois índices.

**Como evitar tiros repetidos?** O jogador passa pela validação; o computador
remove cada coordenada de sua lista com `pop()`.

**Qual a diferença entre JSON e CSV aqui?** JSON guarda o estado completo e
aninhado de uma partida; CSV guarda uma linha de resultado para cada partida.

**Qual biblioteca externa é usada?** Colorama, para as cores no terminal.

**Como evitar duplicação no ranking?** Cada partida tem um identificador. Se ele
já estiver no CSV, o programa mantém o primeiro resultado registrado.

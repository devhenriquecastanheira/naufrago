Guia de estudo do código do Náufrago

Funções e linhas explicadas para a apresentação

Henrique Cesar da Silva Castanheira e Fábio Barbosa Freitas
30 de novembro de 2026

O jogo mantém a partida em um dicionário e distribui o trabalho entre quatro módulos: main coordena, regras decide, interface conversa com o jogador e persistencia grava e lê arquivos. Entender esse caminho ajuda a explicar o programa sem decorar cada linha.

Este guia mostra todo o código dos quatro módulos do ZIP, com números de linha reais e explicações logo abaixo de cada trecho. Inclui também o atalho batalha_naval.py e os testes do repositório, que não fazem parte do ZIP essencial. São 27 funções do jogo, 14 testes e um método de preparação dos testes.

## Como estudar

Primeiro, leia o percurso de uma jogada e o vocabulário. Depois estude main.py, regras.py, interface.py e persistencia.py nessa ordem.

Use o painel de navegação do Word para encontrar um módulo ou uma função. O título da função e os números à esquerda do código ajudam a conferir o arquivo original.

As explicações agrupam linhas que formam a mesma instrução, inclusive parênteses e continuações. Todas as linhas não vazias estão cobertas. Linhas vazias apenas separam blocos visualmente.

Ao explicar uma função, diga: o que recebe, o que faz, o que devolve e se altera algum dado. Treine usando os exemplos deste guia.

O material descreve a versão atual, sem mudar o código do jogo. Se o código mudar, os números e as explicações devem ser revistos. O documento é para estudo e fica separado do ZIP de execução.

## Ordem de consulta

1  Percurso da execução e vocabulário

2  Controle da partida — main.py

3  Regras e estado — regras.py

4  Interface do terminal — interface.py

5  Arquivos e persistência — persistencia.py

6  Atalho da primeira versão — batalha_naval.py

7  Testes automatizados — tests/test_jogo.py

8  Perguntas para treinar e exercícios

## Percurso da execução

**O que acontece ao iniciar?**

Python carrega as importações, define as funções e chega ao bloco if __name__ == "__main__". Esse bloco chama main(). O menu então chama ler_nome, criar_estado e jogar quando o jogador escolhe uma nova partida.

**O que acontece ao digitar 2 4?**

input devolve a string "2 4". interpretar_jogada separa os termos, converte para inteiros, verifica os limites e a repetição e retorna ((1, 3), ""). jogar desempacota a tupla com *acao e chama jogar_rodada. Essa função marca o tiro, atualiza os contadores e, se o jogador ainda não venceu, tira uma coordenada da lista do computador. mostrar_resultados explica os dois disparos; o laço volta a mostrar o tabuleiro atualizado.

**O que acontece ao salvar?**

interpretar_jogada devolve ("s", ""). jogar chama salvar_jogo, que valida o estado, grava JSON em save.tmp e substitui save.json. A partida continua na memória. Ao carregar pelo menu, json.load recupera o estado, validar_estado o confere e jogar retoma a partida.

**O que acontece ao vencer?**

A sexta parte adversária atingida faz perdeu retornar True. jogar_rodada grava resultado="vitoria" e retorna antes do tiro do computador. O laço de jogar termina, os navios são revelados, os pontos são calculados e registrar_resultado acrescenta a partida no ranking se o id ainda não existir.

### O dicionário de estado

versao: formato do save; valor atual 1.

id: identificador único da partida.

nome: nome normalizado do jogador.

jogador e computador: duas matrizes independentes com os símbolos das casas.

tiros_computador: lista embaralhada de coordenadas que ainda serão usadas.

tiros e acertos: contadores do jogador humano.

resultado: em_andamento, vitoria ou derrota.

## Vocabulário para ler o código

**def, parâmetro e argumento**

def declara uma função. Parâmetro é o nome na definição, como estado; argumento é o valor passado na chamada. Um parâmetro com = tem um valor padrão usado quando o argumento é omitido.

**return, print, break e raise**

return entrega um valor e encerra a função; print escreve no terminal; break sai do laço mais próximo; raise sinaliza uma exceção. Uma função sem return explícito devolve None.

**Lista, tupla e dicionário**

Lista é uma sequência mutável, como um tabuleiro. Tupla é uma sequência imutável, como (linha, coluna). Dicionário associa chaves a valores, como estado["tiros"]. Os valores de um dicionário podem ser listas e outros objetos.

**Mutação e referência**

estado e tabuleiro são objetos mutáveis. Alterar estado["tiros"] ou tabuleiro[l][c] dentro de uma função afeta o objeto visto pelo chamador. Apenas atribuir outro objeto à variável local seria diferente. Não se trata de passagem por referência no sentido de poder reatribuir a variável do chamador.

**Índices e intervalos**

Listas começam no índice zero. range(5) gera 0, 1, 2, 3 e 4. O jogador vê 1 a 5; a entrada subtrai 1 e a saída soma 1. registros[:10] seleciona até dez itens e não altera a lista original.

**Condições e curto circuito**

== compara valores; = atribui; != significa diferente. and exige ambas as condições; or exige pelo menos uma; not inverte. and e or podem parar cedo: isso evita acessar índices ou métodos antes de conferir o tipo e os limites.

**Valores verdadeiros e falsos**

False, None, zero e coleções vazias são falsos em if. Uma mensagem de erro não vazia é verdadeira. Por isso if erro detecta falha, e not registros detecta ranking vazio. is None testa especificamente a ausência de um valor.

**Compreensão e gerador**

[expressão for ...] constrói uma lista. Uma expressão como any(NAVIO in linha for linha in tabuleiro) gera os resultados conforme a função os consome, sem precisar criar uma lista intermediária. all exige todos verdadeiros; any aceita um verdadeiro.

**Desempacotamento**

a, b = retorno separa dois valores. *acao expande os dois itens da coordenada como argumentos. Nos testes, **dicionario expande seus pares chave/valor em um novo dicionário.

**Strings e formatação**

strip remove espaços das pontas, lower passa para minúsculas, split separa e join junta. Uma f-string insere expressões entre chaves. :2 define largura mínima e :.1f mostra uma casa decimal. \n representa uma quebra de linha.

**Exceções e with**

try contém operações que podem falhar e except trata tipos específicos de falha. with fecha arquivos ao sair do bloco. Capturar uma exceção não equivale a provar que nenhum outro erro pode ocorrer.

**lambda e ordenação**

lambda cria uma função anônima de uma expressão. No ranking, ela extrai os critérios de ordenação. sort muda a lista; sorted cria outra lista. No validador, sorted serve para comparar conjuntos de posições sem perder a ordem real dos próximos tiros.

## Controle da partida

Arquivo: main.py · 78 linhas · SHA-256: 96fe49abb449

Linhas 1 a 1

```python
001  """Ponto de entrada: execute python main.py."""
```

Docstring do módulo: descreve qual comando inicia o programa. É texto de documentação, não uma chamada de função.

Linhas 3 a 6

```python
003  from interface import (
004      ler_nome, ler_opcao, mostrar_menu, mostrar_partida, mostrar_ranking,
005      mostrar_resultados, preparar_terminal,
006  )
```

Importa da interface as funções de entrada e exibição. Os parênteses permitem distribuir uma única importação entre as linhas 3 a 6; a linha 6 fecha essa lista.

Linhas 7 a 9

```python
007  from persistencia import (
008      carregar_jogo, ler_ranking, ler_regras, registrar_resultado, salvar_jogo,
009  )
```

Importa as operações com arquivos. A linha 8 lista as funções; a linha 9 fecha os parênteses iniciados na 7.

Linhas 10 a 10

```python
010  from regras import calcular_pontos, criar_estado, interpretar_jogada, jogar_rodada
```

Importa as funções que criam o estado, interpretam entradas, processam rodadas e calculam a pontuação.

### Função jogar

Chamadas no jogo: main.py: main.

Linhas 13 a 13

```python
013  def jogar(estado):
```

Define jogar e recebe o dicionário estado. Não cria uma cópia: as funções chamadas podem modificar o mesmo objeto. Termina devolvendo None, explicitamente ao voltar ao menu ou implicitamente no final.

Linhas 14 a 14

```python
014      while estado["resultado"] == "em_andamento":
```

Repete as rodadas enquanto o resultado ainda é em_andamento. Vitória ou derrota fazem a condição ficar falsa na próxima verificação.

Linhas 15 a 15

```python
015          mostrar_partida(estado)
```

Exibe os tabuleiros e os contadores atuais antes de pedir uma entrada.

Linhas 16 a 16

```python
016          entrada = input("\nLinha e coluna (ex.: 2 4) | S salvar | M voltar ao menu: ")
```

input mostra a mensagem e devolve uma string. O caractere de escape \n começa uma nova linha no terminal.

Linhas 17 a 17

```python
017          acao, erro = interpretar_jogada(entrada, estado["computador"])
```

Passa a entrada e o tabuleiro adversário à validação. Desempacota o retorno em acao e erro: erro vazio significa entrada aceita.

Linhas 18 a 19

```python
018          if erro:
019              print(erro)
```

Se erro for uma string não vazia, imprime a mensagem. Como nenhuma rodada é executada nesse ramo, o jogador não perde a vez.

Linhas 20 a 22

```python
020          elif acao == "s":
021              sucesso, erro = salvar_jogo(estado)
022              print("Partida salva em dados/save.json." if sucesso else erro)
```

Se a ação for s, tenta salvar. Recebe sucesso e erro; a expressão condicional imprime a confirmação somente se sucesso for True, caso contrário imprime a mensagem de falha.

Linhas 23 a 26

```python
023          elif acao == "m":
024              opcao = ler_opcao("Voltar sem salvar agora? (s/n): ", ("s", "n"))
025              if opcao == "s":
026                  return
```

Se a ação for m, pede confirmação com opções s/n. Se o usuário escolher s, return encerra jogar e devolve o controle ao menu, sem registrar uma partida incompleta no ranking. Escolher n deixa o laço continuar.

Linhas 27 a 29

```python
027          else:
028              resultados = jogar_rodada(estado, *acao)
029              mostrar_resultados(resultados)
```

O else corresponde a uma coordenada válida. *acao desempacota (linha, coluna) em dois argumentos; jogar_rodada altera o estado e devolve os resultados que a interface apresenta.

Linhas 31 a 31

```python
031      mostrar_partida(estado, revelar=True)
```

Só é alcançada após a partida terminar. revelar=True permite mostrar os navios adversários restantes.

Linhas 32 a 32

```python
032      print("\nVocê venceu!" if estado["resultado"] == "vitoria" else "\nO computador venceu!")
```

A expressão condicional escolhe a mensagem de vitória ou derrota consultando resultado.

Linhas 33 a 33

```python
033      print(f"Pontuação final: {calcular_pontos(estado)}")
```

A f-string chama calcular_pontos e insere o número retornado na mensagem.

Linhas 34 a 34

```python
034      sucesso, erro = registrar_resultado(estado)
```

Tenta registrar a partida concluída e recebe o par sucesso/erro.

Linhas 35 a 35

```python
035      # Uma falha de disco permite tentar novamente sem jogar a partida outra vez.
```

Comentário: explica por que há um novo laço para repetir a gravação. Comentários iniciados com # não são executados.

Linhas 36 a 37

```python
036      while not sucesso:
037          print(erro)
```

Enquanto a gravação falhar, exibe o erro recebido.

Linhas 38 a 39

```python
038          if ler_opcao("Tentar registrar no ranking novamente? (s/n): ", ("s", "n")) == "n":
039              break
```

Pergunta se deve tentar novamente. Se a resposta for n, break sai apenas do laço de tentativa de gravação.

Linhas 40 a 40

```python
040          sucesso, erro = registrar_resultado(estado)
```

Repete o registro e atualiza sucesso/erro. Não joga a partida novamente.

Linhas 41 a 42

```python
041      if sucesso:
042          print("Resultado registrado no ranking (uma vez por partida).")
```

Exibe a confirmação somente quando registrar_resultado informa sucesso, inclusive se o resultado já estava registrado.

### Função main

Linhas 45 a 45

```python
045  def main():
```

Define a função principal, sem parâmetros. Coordena o menu e termina com retorno implícito None.

Linhas 46 a 46

```python
046      preparar_terminal()
```

Prepara as cores do terminal antes de exibir a interface.

Linhas 47 a 49

```python
047      print("Frotas de 3, 2 e 1 casas, sorteadas em tabuleiros 5 x 5.")
048      print("Acerte as 6 partes dos navios adversários antes do computador.")
049      print("Há um único espaço de save; salvar substitui a partida salva anteriormente.")
```

Imprime três informações iniciais: composição da frota, condição de vitória e existência de um único save.

Linhas 50 a 52

```python
050      try:
051          while True:
052              opcao = mostrar_menu()
```

O try delimita o tratamento de interrupções. while True mantém o menu ativo; mostrar_menu só retorna uma das opções permitidas.

Linhas 53 a 54

```python
053              if opcao == "1":
054                  jogar(criar_estado(ler_nome()))
```

Opção 1: a avaliação ocorre de dentro para fora. Primeiro ler_nome, depois criar_estado com esse nome, depois jogar com o dicionário criado.

Linhas 55 a 60

```python
055              elif opcao == "2":
056                  estado, erro = carregar_jogo()
057                  if erro:
058                      print(erro)
059                  else:
060                      jogar(estado)
```

Opção 2: carrega estado/erro. Se houver erro, mostra a mensagem; senão chama jogar com o estado recuperado. O else da linha 59 pertence ao if erro da 57.

Linhas 61 a 66

```python
061              elif opcao == "3":
062                  ranking, erro = ler_ranking()
063                  if erro:
064                      print(erro)
065                  else:
066                      mostrar_ranking(ranking)
```

Opção 3: lê ranking/erro; apresenta uma mensagem de falha ou os registros ordenados.

Linhas 67 a 69

```python
067              elif opcao == "4":
068                  print("Até a próxima!")
069                  break
```

Opção 4: imprime a despedida e break encerra o laço do menu.

Linhas 70 a 72

```python
070              else:
071                  regras, erro = ler_regras()
072                  print(erro if erro else regras)
```

Como o menu já filtrou as opções 1 a 5, este else representa 5. Lê o TXT e imprime seu conteúdo ou a mensagem de erro.

Linhas 73 a 74

```python
073      except (KeyboardInterrupt, EOFError):
074          print("\nJogo encerrado. O progresso desde o último save não foi salvo.")
```

Captura Ctrl+C (KeyboardInterrupt) ou o fim da entrada (EOFError). Mostra um encerramento controlado; não salva automaticamente. Exceções de outros tipos não são capturadas por este except.

Linhas 77 a 78

```python
077  if __name__ == "__main__":
078      main()
```

Quando este arquivo é executado diretamente, __name__ vale __main__ e chama main(). Quando importado por um teste, esta chamada não acontece automaticamente.

## Regras e estado

Arquivo: regras.py · 170 linhas · SHA-256: 025170da8e6a

Linhas 1 a 1

```python
001  """Regras do Náufrago, sem leitura de teclado ou de arquivos."""
```

Docstring: este módulo concentra as regras e não pede dados no teclado nem grava arquivos.

Linhas 3 a 3

```python
003  import random
```

Importa random, usado para embaralhar os tiros e escolher posições de navios.

Linhas 4 a 4

```python
004  from uuid import uuid4
```

Importa uuid4, que cria um identificador aleatório para distinguir partidas. Não é um identificador do jogador.

Linhas 7 a 7

```python
007  TAMANHO = 5
```

Define o tamanho padrão do tabuleiro: cinco linhas e cinco colunas. Maiúsculas indicam uma constante por convenção; Python não impede sua alteração.

Linhas 8 a 8

```python
008  FROTA = (3, 2, 1)
```

Tupla com os tamanhos dos três navios: 3, 2 e 1. Sua soma é 6.

Linhas 9 a 12

```python
009  AGUA = "~"
010  NAVIO = "N"
011  ACERTO = "X"
012  ERRO = "o"
```

Define os símbolos usados em todos os módulos: água desconhecida (~), navio intacto (N), acerto (X) e tiro na água (o). O nome ERRO aqui representa um tiro que não acertou, não uma exceção de Python.

### Função criar tabuleiro

Chamadas no jogo: regras.py: criar_estado.

Linhas 15 a 16

```python
015  def criar_tabuleiro(tamanho=TAMANHO):
016      """Cada linha é uma lista independente para não compartilhar células."""
```

Define criar_tabuleiro com parâmetro padrão 5. A docstring destaca que as linhas devem ser listas independentes. O valor padrão é avaliado quando a função é definida.

Linhas 17 a 17

```python
017      return [[AGUA for _ in range(tamanho)] for _ in range(tamanho)]
```

A compreensão interna cria uma linha de água; a externa cria uma nova linha a cada repetição. _ indica uma variável de repetição cujo valor não interessa. Retorna uma lista de listas nova, sem alterar um tabuleiro existente.

### Função posicoes disponiveis

Chamadas no jogo: regras.py: posicionar_navios.

Linhas 20 a 20

```python
020  def posicoes_disponiveis(tabuleiro, tamanho_navio):
```

Recebe um tabuleiro e o tamanho de um navio. Devolve todas as listas de coordenadas válidas para esse navio, sem modificar o tabuleiro.

Linhas 21 a 21

```python
021      opcoes = []
```

Inicia a lista de opções vazia.

Linhas 22 a 23

```python
022      for linha in range(TAMANHO):
023          for coluna in range(TAMANHO):
```

Percorre cada posição inicial, usando índices de 0 a 4 para linha e coluna.

Linhas 24 a 24

```python
024              for passo_linha, passo_coluna in [(0, 1), (1, 0)]:
```

Testa duas direções: (0, 1) mantém a linha e avança a coluna; (1, 0) avança a linha e mantém a coluna. Não há navios diagonais.

Linhas 25 a 28

```python
025                  posicoes = [
026                      (linha + i * passo_linha, coluna + i * passo_coluna)
027                      for i in range(tamanho_navio)
028                  ]
```

Monta a lista de casas do navio. Para cada i de 0 até tamanho_navio menos 1, soma o deslocamento à posição inicial. A linha 28 fecha a compreensão iniciada na 25.

Linhas 29 a 32

```python
029                  if all(
030                      l < TAMANHO and c < TAMANHO and tabuleiro[l][c] == AGUA
031                      for l, c in posicoes
032                  ):
```

all exige que todas as casas estejam dentro do tabuleiro e ainda sejam água. and avalia da esquerda para a direita e evita acessar uma posição fora dos limites. Não verifica índices negativos porque os laços e os passos só produzem valores não negativos. A linha 32 fecha all e abre o bloco do if.

Linhas 33 a 33

```python
033                      opcoes.append(posicoes)
```

Adiciona a lista inteira de coordenadas como uma opção; append não mistura as casas com as das outras opções.

Linhas 34 a 34

```python
034      return opcoes
```

Retorna as opções encontradas. Para um navio de uma casa, as duas direções produzem a mesma posição; isso não causa sobreposição.

### Função posicionar navios

Chamadas no jogo: regras.py: criar_estado.

Linhas 37 a 38

```python
037  def posicionar_navios(tabuleiro):
038      """Posiciona a frota sem sobreposição e devolve o tabuleiro."""
```

Recebe um tabuleiro, modifica suas células e devolve esse mesmo tabuleiro. A docstring resume a ausência de sobreposição.

Linhas 39 a 39

```python
039      for tamanho_navio in FROTA:
```

Percorre os tamanhos 3, 2 e 1, nessa ordem.

Linhas 40 a 40

```python
040          posicoes = random.choice(posicoes_disponiveis(tabuleiro, tamanho_navio))
```

Calcula as posições atualmente disponíveis e escolhe uma lista delas com random.choice. O sorteio usa o tabuleiro já atualizado pelos navios anteriores.

Linhas 41 a 42

```python
041          for linha, coluna in posicoes:
042              tabuleiro[linha][coluna] = NAVIO
```

Desempacota cada coordenada escolhida e marca a célula como NAVIO.

Linhas 43 a 43

```python
043      return tabuleiro
```

Retorna a referência do tabuleiro preenchido.

### Função criar estado

Chamadas no jogo: main.py: main.

Linhas 46 a 46

```python
046  def criar_estado(nome):
```

Recebe o nome e devolve um dicionário novo que representa uma partida. Usa aleatoriedade, mas não faz entrada ou saída.

Linhas 47 a 47

```python
047      tiros = [(l, c) for l in range(TAMANHO) for c in range(TAMANHO)]
```

Compreensão com dois laços gera as 25 tuplas (linha, coluna), combinando cinco valores de cada índice.

Linhas 48 a 48

```python
048      random.shuffle(tiros)
```

Embaralha tiros no próprio lugar. shuffle modifica a lista e retorna None; por isso não se escreve tiros = random.shuffle(tiros).

Linhas 49 a 49

```python
049      return {
```

Começa a construção do dicionário que será retornado.

Linhas 50 a 50

```python
050          "versao": 1,
```

Guarda a versão do formato de save, usada para recusar arquivos incompatíveis.

Linhas 51 a 51

```python
051          "id": str(uuid4()),
```

Converte o UUID em string para armazená-lo e compará-lo no ranking.

Linhas 52 a 52

```python
052          "nome": nome.strip(),
```

Remove espaços das pontas do nome. No fluxo normal, ler_nome já validou a entrada.

Linhas 53 a 54

```python
053          "jogador": posicionar_navios(criar_tabuleiro()),
054          "computador": posicionar_navios(criar_tabuleiro()),
```

Cria e preenche dois tabuleiros independentes, um para cada participante. Cada chamada de criar_tabuleiro produz novas listas.

Linhas 55 a 55

```python
055          "tiros_computador": tiros,
```

Guarda a lista embaralhada de próximos tiros do computador.

Linhas 56 a 57

```python
056          "tiros": 0,
057          "acertos": 0,
```

Inicializa tiros do jogador e seus acertos em zero.

Linhas 58 a 59

```python
058          "resultado": "em_andamento",
059      }
```

Marca a partida como em_andamento e fecha o dicionário retornado.

### Função interpretar jogada

Chamadas no jogo: main.py: jogar.

Linhas 62 a 63

```python
062  def interpretar_jogada(entrada, tabuleiro):
063      """Retorna (ação, erro). Uma ação de tiro é uma tupla (linha, coluna)."""
```

Recebe texto e tabuleiro adversário. Retorna sempre um par (ação, erro); a ação pode ser s, m, uma tupla de índices ou None. Não modifica o tabuleiro.

Linhas 64 a 64

```python
064      entrada = entrada.strip().lower()
```

strip remove espaços nas pontas e lower converte letras para minúsculas, aceitando S e s como o mesmo comando.

Linhas 65 a 66

```python
065      if entrada in ("s", "m"):
066          return entrada, ""
```

Reconhece os comandos especiais antes de tentar convertê-los em números; devolve o comando e erro vazio.

Linhas 67 a 70

```python
067      try:
068          linha, coluna = map(int, entrada.split())
069      except ValueError:
070          return None, "Digite dois números separados por espaço, S ou M."
```

split separa os termos e map(int, ...) tenta convertê-los. O desempacotamento exige exatamente dois valores. Letras, falta de número ou números em excesso geram ValueError; o except transforma isso em uma mensagem amigável.

Linhas 71 a 72

```python
071      if not (1 <= linha <= TAMANHO and 1 <= coluna <= TAMANHO):
072          return None, f"Linha e coluna devem estar entre 1 e {TAMANHO}."
```

Exige linha e coluna entre 1 e 5, inclusive. A f-string usa TAMANHO na mensagem. A validação acontece antes do acesso ao tabuleiro.

Linhas 73 a 74

```python
073      linha -= 1
074      coluna -= 1
```

Subtrai um de cada valor: a entrada 2 4 vira os índices (1, 3).

Linhas 75 a 76

```python
075      if tabuleiro[linha][coluna] in (ACERTO, ERRO):
076          return None, "Você já atirou nessa posição. Escolha outra."
```

Uma casa com X ou o já recebeu um tiro; retorna None e a mensagem de repetição.

Linhas 77 a 77

```python
077      return (linha, coluna), ""
```

Retorna a coordenada convertida e uma string vazia indicando ausência de erro.

### Função atirar

Chamadas no jogo: regras.py: jogar_rodada.

Linhas 80 a 80

```python
080  def atirar(tabuleiro, linha, coluna):
```

Recebe tabuleiro e índices internos. Modifica uma célula e retorna True para acerto ou False para água. Não valida repetição nem limites; o chamador deve fazer isso.

Linhas 81 a 81

```python
081      acertou = tabuleiro[linha][coluna] == NAVIO
```

Compara o conteúdo da célula com NAVIO e guarda o resultado booleano.

Linhas 82 a 82

```python
082      tabuleiro[linha][coluna] = ACERTO if acertou else ERRO
```

A expressão condicional escreve X se acertou; caso contrário escreve o.

Linhas 83 a 83

```python
083      return acertou
```

Devolve o booleano calculado antes de modificar a célula.

### Função perdeu

Chamadas no jogo: regras.py: jogar_rodada; regras.py: validar_estado.

Linhas 86 a 87

```python
086  def perdeu(tabuleiro):
087      return not any(NAVIO in linha for linha in tabuleiro)
```

Recebe um tabuleiro e retorna True se não existir nenhum N. any procura ao menos uma linha com navio intacto; not inverte o resultado. Não altera o tabuleiro.

### Função jogar rodada

Chamadas no jogo: main.py: jogar.

Linhas 90 a 91

```python
090  def jogar_rodada(estado, linha, coluna):
091      """Atualiza o estado somente após um tiro válido; retorna os dois resultados."""
```

Recebe estado e índices internos, altera a partida e devolve um dicionário com o resultado dos disparos. A docstring descreve o contrato.

Linhas 92 a 93

```python
092      if estado["resultado"] != "em_andamento":
093          raise ValueError("Esta partida já terminou.")
```

Impede rodadas após o fim: raise cria uma exceção ValueError para chamadas inválidas à regra.

Linhas 94 a 95

```python
094      if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
095          raise ValueError("Posição fora do tabuleiro.")
```

Valida índices internos de 0 até 4. É uma segunda proteção, útil mesmo quando a função é chamada fora da interface.

Linhas 96 a 97

```python
096      if estado["computador"][linha][coluna] in (ACERTO, ERRO):
097          raise ValueError("Tiro repetido.")
```

Recusa tiros em casas já marcadas. Como estas verificações vêm antes das alterações, uma chamada inválida não muda os contadores.

Linhas 99 a 99

```python
099      acerto_jogador = atirar(estado["computador"], linha, coluna)
```

Executa o tiro do jogador no tabuleiro do computador e guarda o booleano de acerto.

Linhas 100 a 100

```python
100      estado["tiros"] += 1
```

Acrescenta um ao total de tiros do jogador.

Linhas 101 a 101

```python
101      estado["acertos"] += int(acerto_jogador)
```

Converte True para 1 ou False para 0 e soma aos acertos. Assim, a água não aumenta esse contador.

Linhas 102 a 102

```python
102      resultados = {"acerto_jogador": acerto_jogador, "tiro_computador": None}
```

Cria o retorno parcial com acerto_jogador e tiro_computador=None. None significa que o computador ainda não disparou nesta rodada.

Linhas 103 a 105

```python
103      if perdeu(estado["computador"]):
104          estado["resultado"] = "vitoria"
105          return resultados
```

Se o computador perdeu todos os navios, registra vitoria e retorna imediatamente. O computador não ganha um tiro extra depois da derrota; não existe empate nessa ordem de turnos.

Linhas 107 a 108

```python
107      # A lista foi embaralhada no início; pop() impede tiros repetidos.
108      l, c = estado["tiros_computador"].pop()
```

O comentário lembra que a lista já foi sorteada. pop sem índice retira seu último elemento; l e c recebem a coordenada. A remoção impede repetição.

Linhas 109 a 109

```python
109      resultados["tiro_computador"] = (l, c)
```

Registra a coordenada usada pelo computador para a interface poder anunciá-la.

Linhas 110 a 110

```python
110      resultados["acerto_computador"] = atirar(estado["jogador"], l, c)
```

Dispara no tabuleiro do jogador e adiciona o booleano acerto_computador ao retorno.

Linhas 111 a 112

```python
111      if perdeu(estado["jogador"]):
112          estado["resultado"] = "derrota"
```

Se o jogador não tem mais navios intactos, muda o resultado para derrota.

Linhas 113 a 113

```python
113      return resultados
```

Devolve o dicionário dos resultados. As mudanças no estado permanecem mesmo sem retorná-lo, pois ele é um objeto mutável compartilhado.

### Função calcular pontos

Chamadas no jogo: main.py: jogar; persistencia.py: registrar_resultado.

Linhas 116 a 118

```python
116  def calcular_pontos(estado):
117      """100 por acerto; vencer rende 500 mais 10 por posição não atacada."""
118      pontos = estado["acertos"] * 100
```

Recebe estado e começa com 100 pontos por acerto. A docstring apresenta a fórmula; não modifica estado.

Linhas 119 a 120

```python
119      if estado["resultado"] == "vitoria":
120          pontos += 500 + (TAMANHO * TAMANHO - estado["tiros"]) * 10
```

Somente na vitória, soma 500 e mais 10 por casa não atacada pelo jogador. TAMANHO * TAMANHO vale 25; a quantidade livre é 25 menos tiros.

Linhas 121 a 121

```python
121      return pontos
```

Retorna o inteiro da pontuação. Se houver derrota, mantém somente os pontos por acertos.

### Função calcular precisao

Chamadas no jogo: interface.py: mostrar_partida; persistencia.py: registrar_resultado.

Linhas 124 a 126

```python
124  def calcular_precisao(estado):
125      if estado["tiros"] == 0:
126          return 0.0
```

Recebe estado. Se ainda não há tiros, retorna 0.0 para evitar divisão por zero.

Linhas 127 a 127

```python
127      return round(100.0 * estado["acertos"] / estado["tiros"], 1)
```

Calcula acertos/tiros em porcentagem e arredonda com uma casa decimal. Retorna float; não altera o estado.

### Função validar estado

Chamadas no jogo: persistencia.py: salvar_jogo; persistencia.py: carregar_jogo.

Linhas 130 a 131

```python
130  def validar_estado(estado):
131      """Rejeita saves incompletos ou incoerentes antes de iniciar a partida."""
```

Recebe um objeto e responde se ele tem a estrutura esperada para um save em andamento. Retorna booleano e não modifica os dados.

Linhas 132 a 135

```python
132      if not isinstance(estado, dict):
133          return False
134      if estado.get("versao") != 1 or estado.get("resultado") != "em_andamento":
135          return False
```

Exige dicionário, versão 1 e resultado em_andamento. get retorna None se a chave não existir, permitindo rejeitar campos ausentes sem KeyError.

Linhas 136 a 138

```python
136      for campo in ("id", "nome"):
137          if not isinstance(estado.get(campo), str) or not estado[campo].strip():
138              return False
```

Para id e nome, exige string com conteúdo após strip. O curto-circuito de or evita chamar strip em algo que não é string.

Linhas 139 a 141

```python
139      for campo in ("tiros", "acertos"):
140          if type(estado.get(campo)) is not int or estado[campo] < 0:
141              return False
```

Para tiros e acertos, exige exatamente int e valor não negativo. type(...) is int também recusa True e False, embora bool seja uma subclasse de int.

Linhas 142 a 145

```python
142      for campo in ("jogador", "computador"):
143          tabuleiro = estado.get(campo)
144          if not isinstance(tabuleiro, list) or len(tabuleiro) != TAMANHO:
145              return False
```

Valida jogador e computador. Cada tabuleiro precisa ser uma lista com cinco linhas.

Linhas 146 a 148

```python
146          for linha in tabuleiro:
147              if not isinstance(linha, list) or len(linha) != TAMANHO:
148                  return False
```

Cada linha interna precisa ser uma lista com cinco casas.

Linhas 149 a 150

```python
149              if any(c not in (AGUA, NAVIO, ACERTO, ERRO) for c in linha):
150                  return False
```

any detecta ao menos um símbolo fora do conjunto permitido e rejeita o save.

Linhas 151 a 151

```python
151          partes = sum(l.count(NAVIO) + l.count(ACERTO) for l in tabuleiro)
```

Conta N e X para obter as partes originais da frota: navios atingidos continuam sendo partes, agora representadas por X.

Linhas 152 a 152

```python
152          tiros = sum(l.count(ACERTO) + l.count(ERRO) for l in tabuleiro)
```

Conta X e o para obter quantos tiros aquele tabuleiro recebeu.

Linhas 153 a 154

```python
153          if partes != sum(FROTA) or perdeu(tabuleiro) or tiros != estado["tiros"]:
154              return False
```

Exige seis partes, ao menos um navio intacto e contagem de tiros igual ao contador global. Nos momentos em que se salva uma partida em andamento, ambos os lados já fizeram o mesmo número de disparos.

Linhas 155 a 156

```python
155      if sum(l.count(ACERTO) for l in estado["computador"]) != estado["acertos"]:
156          return False
```

Confere se o total de X no tabuleiro do computador coincide com os acertos do jogador.

Linhas 158 a 160

```python
158      tiros_restantes = estado.get("tiros_computador")
159      if not isinstance(tiros_restantes, list):
160          return False
```

Obtém a sequência dos próximos tiros e exige uma lista.

Linhas 161 a 163

```python
161      for posicao in tiros_restantes:
162          if not isinstance(posicao, (list, tuple)) or len(posicao) != 2:
163              return False
```

Cada posição precisa ser lista ou tupla com dois valores. Ao passar por JSON, as tuplas viram listas; por isso ambos os tipos são aceitos.

Linhas 164 a 165

```python
164          if any(type(n) is not int or not 0 <= n < TAMANHO for n in posicao):
165              return False
```

Exige dois inteiros de 0 a 4, sem aceitar booleanos como índices.

Linhas 166 a 169

```python
166      esperados = [
167          (l, c) for l in range(TAMANHO) for c in range(TAMANHO)
168          if estado["jogador"][l][c] in (AGUA, NAVIO)
169      ]
```

Reconstrói as coordenadas ainda não atacadas no tabuleiro do jogador: casas com ~ ou N. A linha 167 gera as combinações; a 168 filtra; a 169 fecha a lista.

Linhas 170 a 170

```python
170      return sorted(tuple(p) for p in tiros_restantes) == sorted(esperados)
```

Converte as posições carregadas para tuplas e compara as listas ordenadas. Confere conteúdo e quantidade, detectando faltas e duplicações. sorted cria novas listas e não reordena a sequência real de tiros do estado.

## Interface do terminal

Arquivo: interface.py · 71 linhas · SHA-256: 12b469a7245b

Linhas 1 a 1

```python
001  """Menus, leitura de teclado e cores do terminal."""
```

Docstring: reúne a interação com a pessoa e a aparência do terminal.

Linhas 3 a 3

```python
003  from colorama import Fore, Style, just_fix_windows_console
```

Importa códigos de cores (Fore), reset de estilo (Style) e o ajuste de console do Colorama. É a única biblioteca externa usada pelo jogo.

Linhas 5 a 5

```python
005  from regras import ACERTO, AGUA, ERRO, NAVIO, TAMANHO, calcular_precisao
```

Importa símbolos, tamanho e cálculo de precisão do módulo de regras para manter a apresentação consistente.

### Função preparar terminal

Chamadas no jogo: main.py: main.

Linhas 8 a 9

```python
008  def preparar_terminal():
009      just_fix_windows_console()
```

preparar_terminal não recebe parâmetros. Chama o ajuste do Colorama para compatibilidade com o console Windows; retorna None. Não instala bibliotecas nem altera as regras.

### Função colorir

Chamadas no jogo: interface.py: mostrar_menu; interface.py: mostrar_tabuleiro.

Linhas 12 a 13

```python
012  def colorir(texto, cor=""):
013      return cor + texto + Style.RESET_ALL
```

colorir recebe texto e uma cor opcional, vazia por padrão. Retorna uma string formada pelo código da cor, texto e RESET_ALL para não deixar a cor vazar ao texto seguinte. Ela não imprime por conta própria.

### Função ler opcao

Chamadas no jogo: main.py: jogar; interface.py: mostrar_menu.

Linhas 16 a 16

```python
016  def ler_opcao(mensagem, opcoes):
```

ler_opcao recebe a mensagem e uma coleção de opções válidas; devolve uma string aceita.

Linhas 17 a 18

```python
017      while True:
018          opcao = input(mensagem).strip().lower()
```

Repete a leitura indefinidamente; input lê texto, strip remove espaços externos e lower normaliza letras.

Linhas 19 a 20

```python
019          if opcao in opcoes:
020              return opcao
```

Se o texto estiver entre as opções permitidas, return encerra o laço e a função.

Linhas 21 a 21

```python
021          print("Opção inválida. Tente novamente.")
```

Se a opção for inválida, mostra a mensagem e a repetição continua.

### Função ler nome

Chamadas no jogo: main.py: main.

Linhas 24 a 25

```python
024  def ler_nome():
025      while True:
```

ler_nome não recebe parâmetros e repete até obter um nome válido.

Linhas 26 a 26

```python
026          nome = " ".join(input("Nome do jogador: ").split())
```

split sem argumento separa por espaços em branco e descarta repetições; join junta com um único espaço. Assim, remove espaços excedentes entre palavras e nas pontas.

Linhas 27 a 28

```python
027          if 1 <= len(nome) <= 30 and nome.isprintable():
028              return nome
```

Exige de 1 a 30 caracteres e que sejam imprimíveis. isprintable permite letras acentuadas e de outros alfabetos, mas recusa caracteres de controle. Retorna o nome normalizado.

Linhas 29 a 29

```python
029          print("Use um nome com 1 a 30 caracteres visíveis.")
```

Explica a restrição e volta a pedir o nome quando a condição falha.

### Função mostrar menu

Chamadas no jogo: main.py: main.

Linhas 32 a 35

```python
032  def mostrar_menu():
033      print(colorir("\n=== NÁUFRAGO ===", Fore.CYAN))
034      print("1 - Novo jogo\n2 - Carregar jogo\n3 - Ranking\n4 - Sair\n5 - Regras")
035      return ler_opcao("Escolha: ", ("1", "2", "3", "4", "5"))
```

mostrar_menu não recebe parâmetros. Imprime título colorido e opções; \n separa linhas. A chamada a ler_opcao só aceita strings 1 a 5; retorna a opção escolhida, sem executar sua ação.

### Função mostrar tabuleiro

Chamadas no jogo: interface.py: mostrar_partida.

Linhas 38 a 38

```python
038  def mostrar_tabuleiro(tabuleiro, ocultar_navios=False):
```

mostrar_tabuleiro recebe uma matriz e um sinalizador opcional para ocultar navios. Sua saída é no terminal; retorna None e não modifica a matriz.

Linhas 39 a 39

```python
039      cores = {AGUA: Fore.BLUE, NAVIO: Fore.GREEN, ACERTO: Fore.RED, ERRO: Fore.YELLOW}
```

Dicionário associa cada símbolo a uma cor. cores[c] consulta a cor do símbolo c.

Linhas 40 a 40

```python
040      print("    " + " ".join(str(n) for n in range(1, TAMANHO + 1)))
```

range(1, TAMANHO + 1) gera 1 a 5. str converte os números e join os separa por espaços para formar o cabeçalho das colunas.

Linhas 41 a 41

```python
041      for numero, linha in enumerate(tabuleiro, start=1):
```

enumerate percorre as linhas e fornece um número visível começando em 1.

Linhas 42 a 42

```python
042          simbolos = [AGUA if ocultar_navios and c == NAVIO else c for c in linha]
```

Cria uma nova lista só para exibição. Se ocultar_navios e a casa for N, apresenta ~; senão conserva o símbolo. Os N continuam no tabuleiro real.

Linhas 43 a 43

```python
043          print(f"{numero:2}  " + " ".join(colorir(c, cores[c]) for c in simbolos))
```

{numero:2} reserva largura mínima de dois caracteres. O gerador colorir(c, cores[c]) colore cada casa e join monta a linha impressa.

### Função mostrar partida

Chamadas no jogo: main.py: jogar.

Linhas 46 a 46

```python
046  def mostrar_partida(estado, revelar=False):
```

mostrar_partida recebe estado e revelar=False. Não altera a partida; reúne as chamadas de exibição e retorna None.

Linhas 47 a 48

```python
047      print(f"\nJogador: {estado['nome']} | Tiros: {estado['tiros']} | "
048            f"Acertos: {estado['acertos']} | Precisão: {calcular_precisao(estado):.1f}%")
```

Duas f-strings adjacentes formam uma única mensagem. Mostram nome, tiros, acertos e precisão. :.1f formata o float com uma casa decimal; % é um caractere literal após o número.

Linhas 49 a 50

```python
049      print("\nSEU TABULEIRO")
050      mostrar_tabuleiro(estado["jogador"])
```

Imprime o título e o tabuleiro do jogador com os navios visíveis, usando o argumento padrão ocultar_navios=False.

Linhas 51 a 52

```python
051      print("\nTABULEIRO DO COMPUTADOR")
052      mostrar_tabuleiro(estado["computador"], ocultar_navios=not revelar)
```

Imprime o adversário com ocultar_navios=not revelar. Durante a partida, revelar=False gera ocultação=True; no final, revelar=True deixa todos os navios visíveis.

Linhas 53 a 53

```python
053      print("\n~ água | N navio | X acerto | o tiro na água")
```

Mostra a legenda dos quatro símbolos.

### Função mostrar resultados

Chamadas no jogo: main.py: jogar.

Linhas 56 a 57

```python
056  def mostrar_resultados(resultados):
057      print("Você acertou um navio!" if resultados["acerto_jogador"] else "Seu tiro caiu na água.")
```

mostrar_resultados recebe o dicionário de uma rodada. A primeira mensagem depende do booleano acerto_jogador; a função apenas imprime e retorna None.

Linhas 58 a 58

```python
058      if resultados["tiro_computador"] is not None:
```

Só mostra um tiro do computador se ele realmente ocorreu. is not None diferencia ausência de tiro de uma coordenada válida que contenha zero.

Linhas 59 a 60

```python
059          linha, coluna = resultados["tiro_computador"]
060          print(f"O computador atirou em {linha + 1} {coluna + 1}.")
```

Desempacota os índices e soma 1 para anunciar linha/coluna na convenção de 1 a 5 usada pelo jogador.

Linhas 61 a 61

```python
061          print("Ele acertou seu navio!" if resultados["acerto_computador"] else "O tiro dele caiu na água.")
```

Informa acerto ou água do computador consultando o campo que jogar_rodada adiciona quando existe esse disparo.

### Função mostrar ranking

Chamadas no jogo: main.py: main.

Linhas 64 a 65

```python
064  def mostrar_ranking(registros):
065      print("\n=== RANKING (10 MELHORES) ===")
```

mostrar_ranking recebe os registros já ordenados e imprime o título; não lê nem escreve arquivos.

Linhas 66 a 67

```python
066      if not registros:
067          print("Ainda não há partidas registradas.")
```

Uma lista vazia é falsa em um if. not registros detecta que ainda não há resultados e mostra a mensagem correspondente.

Linhas 68 a 68

```python
068      for posicao, item in enumerate(registros[:10], start=1):
```

registros[:10] pega no máximo os dez primeiros sem modificar a lista original. enumerate numera suas posições a partir de 1.

Linhas 69 a 69

```python
069          resultado = "Vitória" if item["resultado"] == "vitoria" else "Derrota"
```

Traduz o valor interno vitoria/derrota para o texto apresentado.

Linhas 70 a 71

```python
070          print(f"{posicao:2}. {item['nome']} | {item['pontos']} pontos | {resultado} | "
071                f"{item['tiros']} tiros | {item['precisao']:.1f}% | {item['data']}")
```

Duas f-strings compõem a linha com posição, nome, pontos, resultado, tiros, precisão formatada e data. A função termina com retorno implícito None.

## Arquivos e persistência

Arquivo: persistencia.py · 106 linhas · SHA-256: 83bcffc36d25

Linhas 1 a 1

```python
001  """Arquivos do jogo. Cada operação devolve seu resultado e uma mensagem de erro."""
```

Docstring explica o padrão de retorno: os chamadores recebem um resultado e uma mensagem de erro.

Linhas 3 a 7

```python
003  import csv
004  import json
005  import math
006  from datetime import datetime
007  from pathlib import Path
```

Importa CSV, JSON, funções matemáticas, data/hora e caminhos. csv e json cuidam dos formatos; math valida números finitos; datetime fornece o instante; Path manipula caminhos entre sistemas.

Linhas 9 a 9

```python
009  from regras import calcular_pontos, calcular_precisao, validar_estado
```

Importa os cálculos e a validação das regras. Persistência não decide por conta própria como contar pontos.

Linhas 12 a 12

```python
012  PASTA_DADOS = Path(__file__).resolve().parent / "dados"
```

__file__ é o caminho deste módulo. resolve obtém o absoluto, parent pega a pasta e / acrescenta dados. Assim, os arquivos ficam junto do jogo mesmo que ele seja iniciado a partir de outra pasta.

Linhas 13 a 13

```python
013  CAMPOS_RANKING = ["id", "nome", "pontos", "resultado", "tiros", "precisao", "data"]
```

Define os nomes e a ordem das colunas do CSV; a mesma lista é usada na leitura e na escrita.

### Função salvar jogo

Chamadas no jogo: main.py: jogar.

Linhas 16 a 16

```python
016  def salvar_jogo(estado, pasta=PASTA_DADOS):
```

salvar_jogo recebe estado e uma pasta opcional. Retorna (True, erro vazio) ou (False, mensagem). O parâmetro pasta permite usar diretórios temporários nos testes.

Linhas 17 a 18

```python
017      if not validar_estado(estado):
018          return False, "Não é possível salvar: estado da partida inválido."
```

Recusa um estado inválido antes de escrever qualquer arquivo.

Linhas 19 a 20

```python
019      try:
020          pasta.mkdir(parents=True, exist_ok=True)
```

Dentro do try, cria a pasta se necessário. parents=True cria pastas superiores faltantes; exist_ok=True aceita a pasta já existente.

Linhas 21 a 21

```python
021          temporario = pasta / "save.tmp"
```

Define um caminho temporário, save.tmp, na mesma pasta do save.

Linhas 22 a 22

```python
022          with temporario.open("w", encoding="utf-8") as arquivo:
```

Abre o temporário em modo w, que cria ou sobrescreve, com UTF-8. with fecha o arquivo mesmo se ocorrer uma exceção.

Linhas 23 a 23

```python
023              json.dump(estado, arquivo, ensure_ascii=False, indent=2)
```

json.dump serializa o dicionário para o arquivo. ensure_ascii=False mantém acentos legíveis; indent=2 formata o JSON com recuo. Tuplas são representadas como arrays.

Linhas 24 a 25

```python
024          # O save anterior só é substituído depois de escrever o novo por completo.
025          temporario.replace(pasta / "save.json")
```

Depois de fechar o temporário, replace substitui save.json. Assim, uma falha antes da substituição não trunca o save anterior. Isso não é uma promessa de proteção contra qualquer falha física do disco.

Linhas 26 a 26

```python
026          return True, ""
```

Informa sucesso com uma mensagem de erro vazia.

Linhas 27 a 28

```python
027      except (OSError, ValueError, TypeError) as erro:
028          return False, f"Não foi possível salvar a partida: {erro}"
```

Captura falhas de disco/permissão e erros de valor ou de serialização. as erro guarda a exceção para compor a mensagem; a função não encerra o programa.

### Função carregar jogo

Chamadas no jogo: main.py: main.

Linhas 31 a 34

```python
031  def carregar_jogo(pasta=PASTA_DADOS):
032      try:
033          with (pasta / "save.json").open(encoding="utf-8") as arquivo:
034              estado = json.load(arquivo)
```

carregar_jogo recebe a pasta opcional. Abre save.json em leitura UTF-8 (modo r implícito) e json.load reconstrói um objeto Python.

Linhas 35 a 36

```python
035          if not validar_estado(estado):
036              return None, "O save contém dados inválidos ou uma versão incompatível."
```

Confere estrutura e coerência antes de permitir que o objeto entre no jogo. Se inválido, retorna None e a mensagem.

Linhas 37 a 37

```python
037          return estado, ""
```

No sucesso, devolve estado e erro vazio. As coordenadas que eram tuplas podem voltar como listas, e as regras aceitam isso.

Linhas 38 a 39

```python
038      except FileNotFoundError:
039          return None, "Nenhuma partida salva. Comece um novo jogo."
```

Arquivo inexistente ganha uma mensagem própria sugerindo iniciar uma nova partida.

Linhas 40 a 41

```python
040      except (OSError, ValueError, RecursionError) as erro:
041          return None, f"Não foi possível carregar a partida: {erro}"
```

Outros problemas de leitura, JSON inválido ou aninhamento excessivo resultam em None e mensagem. Erros de decodificação Unicode também são subclasses de ValueError.

### Função ler ranking

Chamadas no jogo: main.py: main; persistencia.py: registrar_resultado.

Linhas 44 a 47

```python
044  def ler_ranking(pasta=PASTA_DADOS):
045      try:
046          with (pasta / "ranking.csv").open(newline="", encoding="utf-8") as arquivo:
047              leitor = csv.DictReader(arquivo)
```

ler_ranking recebe a pasta. Abre o CSV em UTF-8 com newline vazio para deixar o módulo csv tratar as quebras de linha; DictReader transforma cada registro em um dicionário usando o cabeçalho.

Linhas 48 a 49

```python
048              if leitor.fieldnames != CAMPOS_RANKING:
049                  return [], "O cabeçalho do ranking é inválido."
```

Exige exatamente os nomes e a ordem de CAMPOS_RANKING. Um cabeçalho diferente gera lista vazia e mensagem de erro.

Linhas 50 a 51

```python
050              registros = []
051              for linha in leitor:
```

Inicia a lista de registros e percorre as linhas fornecidas pelo leitor.

Linhas 52 a 53

```python
052                  if None in linha or any(linha[c] is None for c in CAMPOS_RANKING):
053                      raise ValueError("linha incompleta no ranking")
```

None como chave indica colunas extras; None como valor indica coluna faltante. O teste com any procura campos ausentes. raise ValueError encaminha a falha ao except abaixo.

Linhas 54 a 56

```python
054                  linha["pontos"] = int(linha["pontos"])
055                  linha["tiros"] = int(linha["tiros"])
056                  linha["precisao"] = float(linha["precisao"])
```

Converte números que vieram como texto: pontos e tiros em int, precisão em float. Texto não numérico pode gerar ValueError e ser tratado.

Linhas 57 a 61

```python
057                  if (linha["pontos"] < 0 or not 1 <= linha["tiros"] <= 25
058                          or not math.isfinite(linha["precisao"])
059                          or not 0 <= linha["precisao"] <= 100
060                          or linha["resultado"] not in ("vitoria", "derrota")):
061                      raise ValueError("valores inválidos no ranking")
```

Rejeita pontos negativos; tiros fora de 1 a 25; precisão infinita, NaN ou fora de 0 a 100; e resultados diferentes de vitoria/derrota. math.isfinite é importante porque float aceita textos como nan e inf. A condição ocupa as linhas 57 a 60; a 61 lança o erro.

Linhas 62 a 62

```python
062                  registros.append(linha)
```

Acumula o registro já convertido na lista.

Linhas 63 a 63

```python
063          registros.sort(key=lambda item: (-item["pontos"], item["tiros"], item["data"]))
```

sort ordena a própria lista. lambda cria uma função pequena que devolve três critérios: -pontos coloca maior pontuação primeiro; tiros coloca menor número primeiro; data desempata pela mais antiga. O formato ano-mês-dia permite comparar datas como strings neste padrão.

Linhas 64 a 64

```python
064          return registros, ""
```

Devolve os registros ordenados e erro vazio.

Linhas 65 a 66

```python
065      except FileNotFoundError:
066          return [], ""
```

A ausência do CSV é normal antes da primeira partida concluída; retorna lista vazia sem erro.

Linhas 67 a 68

```python
067      except (OSError, ValueError, csv.Error) as erro:
068          return [], f"Não foi possível ler o ranking: {erro}"
```

Trata erros de disco, conversão e formato CSV. Não sobrescreve um arquivo inválido silenciosamente.

### Função registrar resultado

Chamadas no jogo: main.py: jogar.

Linhas 71 a 73

```python
071  def registrar_resultado(estado, pasta=PASTA_DADOS):
072      if estado["resultado"] not in ("vitoria", "derrota"):
073          return False, "Somente partidas concluídas entram no ranking."
```

registrar_resultado recebe estado e pasta. Só aceita resultado final, vitoria ou derrota; uma partida em andamento retorna False com mensagem.

Linhas 74 a 76

```python
074      ranking, erro = ler_ranking(pasta)
075      if erro:
076          return False, erro
```

Lê o ranking existente. Se houver erro, interrompe a gravação e repassa a mensagem.

Linhas 77 a 78

```python
077      if any(item["id"] == estado["id"] for item in ranking):
078          return True, ""  # Carregar o mesmo save não duplica o resultado.
```

any procura um registro com o mesmo id. Se existir, retorna sucesso sem escrever outra linha; esse comportamento evita duplicação ao recarregar um save.

Linhas 79 a 81

```python
079      registro = {
080          "id": estado["id"],
081          "nome": estado["nome"],
```

Começa o dicionário de uma linha do CSV e copia id e nome.

Linhas 82 a 82

```python
082          "pontos": str(calcular_pontos(estado)),
```

Calcula os pontos e converte o número para texto.

Linhas 83 a 85

```python
083          "resultado": estado["resultado"],
084          "tiros": str(estado["tiros"]),
085          "precisao": str(calcular_precisao(estado)),
```

Copia resultado e tiros e calcula precisão. Converte os números para strings de gravação.

Linhas 86 a 87

```python
086          "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
087      }
```

Registra a data/hora local da máquina. strftime usa ano, mês, dia, hora de 24 horas, minuto e segundo; a linha 87 fecha o dicionário.

Linhas 88 a 91

```python
088      try:
089          pasta.mkdir(parents=True, exist_ok=True)
090          caminho = pasta / "ranking.csv"
091          novo_arquivo = not caminho.exists()
```

Inicia o try de gravação, garante a pasta, define ranking.csv e guarda se o arquivo ainda não existe. Essa verificação é feita antes de abrir em modo append.

Linhas 92 a 93

```python
092          with caminho.open("a", newline="", encoding="utf-8") as arquivo:
093              escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_RANKING)
```

Modo a acrescenta no final sem apagar linhas anteriores. DictWriter recebe a ordem das colunas; newline vazio evita linhas em branco extras em plataformas como Windows.

Linhas 94 a 95

```python
094              if novo_arquivo:
095                  escritor.writeheader()
```

Escreve o cabeçalho somente na criação de um novo arquivo.

Linhas 96 a 96

```python
096              escritor.writerow(registro)
```

Escreve uma linha com os campos do registro; o módulo csv trata vírgulas no nome colocando aspas quando necessário.

Linhas 97 a 99

```python
097          return True, ""
098      except (OSError, ValueError, csv.Error) as erro:
099          return False, f"Não foi possível registrar o resultado: {erro}"
```

Retorna sucesso após fechar o arquivo, ou False/mensagem em falhas de disco, valores ou CSV. Esta gravação em append não usa o mesmo esquema de arquivo temporário do save.

### Função ler regras

Chamadas no jogo: main.py: main.

Linhas 102 a 104

```python
102  def ler_regras(pasta=PASTA_DADOS):
103      try:
104          return (pasta / "regras.txt").read_text(encoding="utf-8"), ""
```

ler_regras recebe pasta e lê regras.txt inteiro em UTF-8. Retorna texto e erro vazio; não modifica o arquivo.

Linhas 105 a 106

```python
105      except (OSError, UnicodeError) as erro:
106          return "", f"Não foi possível ler as regras: {erro}"
```

Trata falha de arquivo ou codificação, retornando texto vazio e mensagem de erro.

## Atalho da primeira versão

Arquivo: batalha_naval.py · 7 linhas · SHA-256: 5ecafe1aa4d8

Linhas 1 a 1

```python
001  """Atalho para manter o comando da primeira versão funcionando."""
```

Docstring: este arquivo conserva o comando antigo como um atalho. Ele está no repositório, mas não é necessário e não está no ZIP essencial.

Linhas 3 a 3

```python
003  from main import main
```

Importa a função main do módulo main; o primeiro main é o nome do arquivo sem .py e o segundo é o nome da função.

Linhas 6 a 7

```python
006  if __name__ == "__main__":
007      main()
```

Só chama main quando este atalho é executado diretamente. Não contém uma segunda implementação do jogo.

## Testes automatizados

Arquivo: tests/test_jogo.py · 170 linhas · SHA-256: 8de519c08be2

Os testes usam unittest. Cada assert verifica uma expectativa e falha se ela não for atendida. Os nomes test_ são descobertos automaticamente. setUp prepara cada teste da classe de arquivos. Os testes não estão no ZIP essencial; para executá-los no repositório, use python -m unittest discover -s tests -v.

Linhas 1 a 1

```python
001  """Testes de regras, persistência e fluxo completo; não alteram os dados reais."""
```

Docstring: os testes verificam regras, arquivos e fluxo sem usar os dados pessoais do jogo.

Linhas 3 a 11

```python
003  import copy
004  import csv
005  import io
006  import json
007  from contextlib import redirect_stdout
008  from pathlib import Path
009  from tempfile import TemporaryDirectory
010  import unittest
011  from unittest.mock import patch
```

copy permite cópia profunda; io oferece um terminal em memória; json serializa para comparação; redirect_stdout captura print; Path manipula caminhos; TemporaryDirectory cria pastas descartáveis; unittest fornece testes e assertivas; patch substitui dependências temporariamente. csv está importado, mas não é utilizado neste arquivo.

Linhas 13 a 15

```python
013  import main
014  import persistencia as arquivos
015  import regras as jogo
```

Importa os módulos reais. as cria apelidos: arquivos significa persistencia e jogo significa regras.

Linhas 18 a 18

```python
018  class TesteRegras(unittest.TestCase):
```

Define uma classe que herda de unittest.TestCase e ganha métodos de verificação. A descoberta de testes procura métodos cujo nome começa com test_.

### Teste frotas e partidas completas

Simula 100 sementes. Antes de cada rodada válida, confere o estado; ao fim exige no máximo 25 tiros e que o conjunto dos resultados observados contenha vitória e derrota. A semente permite repetir um cenário; não significa que todas as partidas possíveis foram testadas.

Linhas 19 a 23

```python
019      def test_frotas_e_partidas_completas(self):
020          resultados = set()
021          for seed in range(100):
022              jogo.random.seed(seed)
023              estado = jogo.criar_estado("Henrique")
```

Define o primeiro teste. self é a instância do caso de teste. set guarda resultados sem repetição; o laço escolhe 100 sementes, fixa a aleatoriedade e cria uma partida para cada semente.

Linhas 24 a 28

```python
024              for l in range(5):
025                  for c in range(5):
026                      if estado["resultado"] == "em_andamento":
027                          self.assertTrue(jogo.validar_estado(estado))
028                          jogo.jogar_rodada(estado, l, c)
```

Percorre as 25 coordenadas. Enquanto a partida estiver ativa, assertTrue exige um estado válido e então executa a rodada.

Linhas 29 a 31

```python
029              resultados.add(estado["resultado"])
030              self.assertLessEqual(estado["tiros"], 25)
031          self.assertEqual(resultados, {"vitoria", "derrota"})
```

Acumula o resultado de cada partida; assertLessEqual limita os tiros a 25. Fora do laço das sementes, assertEqual exige que o conjunto contenha vitória e derrota.

### Teste validacao de entrada e repeticao

Passa entradas vazias, não numéricas, incompletas, fora dos limites e repetidas. Confere ação None e erro; também confere a conversão de 2 4 para (1, 3) e a normalização de S.

Linhas 33 a 35

```python
033      def test_validacao_de_entrada_e_repeticao(self):
034          tabuleiro = jogo.criar_tabuleiro()
035          tabuleiro[0][0] = jogo.ACERTO
```

Prepara uma matriz e marca (0, 0) como já atingida para testar repetição.

Linhas 36 a 40

```python
036          for entrada in ["", "abc", "1", "1 2 3", "0 1", "6 2", "-1 2", "1 1"]:
037              with self.subTest(entrada=entrada):
038                  acao, erro = jogo.interpretar_jogada(entrada, tabuleiro)
039                  self.assertIsNone(acao)
040                  self.assertTrue(erro)
```

Percorre entradas inválidas. subTest identifica qual entrada falhou sem perder as outras verificações. Desempacota o retorno e exige ação None e mensagem não vazia.

Linhas 41 a 42

```python
041          self.assertEqual(jogo.interpretar_jogada(" 2 4 ", tabuleiro), ((1, 3), ""))
042          self.assertEqual(jogo.interpretar_jogada(" S ", tabuleiro), ("s", ""))
```

Confere duas entradas válidas: coordenada com espaços e comando S maiúsculo. Compara o par completo de retorno.

### Teste tiro repetido nao altera estado

Faz um tiro, copia profundamente o estado, tenta repeti-lo e exige ValueError. Depois compara o estado com a cópia para garantir que a chamada rejeitada não alterou nada.

Linhas 44 a 47

```python
044      def test_tiro_repetido_nao_altera_estado(self):
045          estado = jogo.criar_estado("Henrique")
046          jogo.jogar_rodada(estado, 0, 0)
047          antes = copy.deepcopy(estado)
```

Cria uma partida, faz um tiro e guarda uma cópia profunda. deepcopy copia também listas e dicionários internos, permitindo detectar mudanças indevidas.

Linhas 48 a 50

```python
048          with self.assertRaises(ValueError):
049              jogo.jogar_rodada(estado, 0, 0)
050          self.assertEqual(estado, antes)
```

assertRaises exige ValueError na repetição do mesmo tiro. Depois, assertEqual exige que o estado tenha permanecido igual à cópia.

### Teste vitoria sem tiro extra e pontuacao

Atira apenas nas seis casas de navios do cenário de teste. Exige vitória, nenhum tiro adicional do computador, 20 posições restantes, 1290 pontos e 100% de precisão.

Linhas 52 a 55

```python
052      def test_vitoria_sem_tiro_extra_e_pontuacao(self):
053          estado = jogo.criar_estado("Henrique")
054          navios = [(l, c) for l in range(5) for c in range(5)
055                    if estado["computador"][l][c] == jogo.NAVIO]
```

Cria uma partida e lista as coordenadas reais dos navios adversários. O teste pode olhar essa informação para montar um cenário determinístico; o computador do jogo não faz essa consulta para escolher tiros.

Linhas 56 a 57

```python
056          for l, c in navios:
057              resultado = jogo.jogar_rodada(estado, l, c)
```

Atira nas seis partes da frota e mantém o retorno da última rodada.

Linhas 58 a 62

```python
058          self.assertEqual(estado["resultado"], "vitoria")
059          self.assertIsNone(resultado["tiro_computador"])
060          self.assertEqual(len(estado["tiros_computador"]), 20)
061          self.assertEqual(jogo.calcular_pontos(estado), 1290)
062          self.assertEqual(jogo.calcular_precisao(estado), 100.0)
```

Exige vitória, ausência de tiro extra, 20 posições restantes do computador, 1290 pontos e 100% de precisão. Houve só cinco tiros do computador, pois o sexto acerto encerra imediatamente a partida.

### Teste tabuleiros independentes e precisao inicial

Muda uma célula e verifica que outra linha não mudou por compartilhamento de lista. Confere precisão 0.0 antes do primeiro tiro.

Linhas 64 a 68

```python
064      def test_tabuleiros_independentes_e_precisao_inicial(self):
065          tabuleiro = jogo.criar_tabuleiro()
066          tabuleiro[0][0] = jogo.NAVIO
067          self.assertEqual(tabuleiro[1][0], jogo.AGUA)
068          self.assertEqual(jogo.calcular_precisao(jogo.criar_estado("A")), 0.0)
```

Cria uma matriz, altera uma casa e confere que a outra linha não foi alterada. Em seguida, verifica a precisão de uma partida sem tiros.

### Teste ocultacao dos navios

Captura a saída em StringIO. No trecho adversário, exige ausência de N e presença de X. Usa ** para criar um dicionário com os campos de outro, substituindo computador.

Linhas 70 a 73

```python
070      def test_ocultacao_dos_navios(self):
071          tabuleiro = jogo.criar_tabuleiro()
072          tabuleiro[0][0] = jogo.NAVIO
073          tabuleiro[1][1] = jogo.ACERTO
```

Prepara uma matriz com um navio intacto e um acerto para verificar a ocultação.

Linhas 74 a 75

```python
074          with redirect_stdout(io.StringIO()) as saida:
075              main.mostrar_partida({**jogo.criar_estado("A"), "computador": tabuleiro})
```

StringIO recebe o texto de print dentro de redirect_stdout. ** expande os campos de um estado novo, e a chave computador posterior substitui somente esse campo.

Linhas 76 a 78

```python
076          adversario = saida.getvalue().split("TABULEIRO DO COMPUTADOR")[1].split("~ água")[0]
077          self.assertNotIn(jogo.NAVIO, adversario)
078          self.assertIn(jogo.ACERTO, adversario)
```

Recorta a seção do adversário entre título e legenda. Exige que N não apareça e que X apareça, isolando esse trecho do tabuleiro do jogador e da legenda.

### Preparação dos testes

Prepara cada teste de arquivos com uma pasta temporária, registra sua limpeza automática e cria um estado. setUp é executado antes de cada método test_ dessa classe, não é um dos 14 testes.

Linhas 81 a 86

```python
081  class TesteArquivos(unittest.TestCase):
082      def setUp(self):
083          self.temporario = TemporaryDirectory()
084          self.addCleanup(self.temporario.cleanup)
085          self.pasta = Path(self.temporario.name)
086          self.estado = jogo.criar_estado("Henrique, Capitão")
```

A classe de arquivos também herda TestCase. setUp roda antes de cada teste: cria pasta temporária, registra cleanup para executá-lo depois, guarda seu Path e cria um estado com vírgula e acento no nome.

### Teste salvar carregar preserva proximo turno

Salva depois de uma rodada, carrega e compara a representação JSON para aceitar a conversão tupla/lista. Faz a mesma próxima jogada nos dois estados e exige os mesmos resultados.

Linhas 88 a 90

```python
088      def test_salvar_carregar_preserva_proximo_turno(self):
089          jogo.jogar_rodada(self.estado, 0, 0)
090          self.assertEqual(arquivos.salvar_jogo(self.estado, self.pasta), (True, ""))
```

Faz uma rodada e exige que salvar retorne sucesso e mensagem vazia usando a pasta temporária.

Linhas 91 a 94

```python
091          carregado, erro = arquivos.carregar_jogo(self.pasta)
092          self.assertFalse(erro)
093          self.assertEqual(json.dumps(self.estado), json.dumps(carregado))
094          self.assertEqual(jogo.jogar_rodada(self.estado, 0, 1), jogo.jogar_rodada(carregado, 0, 1))
```

Carrega, exige ausência de erro e compara os dois estados serializados como JSON. Isso normaliza a diferença tupla/lista. Por fim, exige que a mesma próxima jogada produza os mesmos resultados nos dois estados.

### Teste save ausente corrompido e incompativel

Testa arquivo inexistente, JSON quebrado, tipos incorretos, dicionários incompletos e versão incompatível. Exige None e mensagem, em vez de prosseguir com dados inválidos.

Linhas 96 a 97

```python
096      def test_save_ausente_corrompido_e_incompativel(self):
097          self.assertIsNone(arquivos.carregar_jogo(self.pasta)[0])
```

Confere que carregar sem save devolve None na primeira posição do retorno.

Linhas 98 a 102

```python
098          for conteudo in ['{', '[]', '{}', '{"versao": 99}', '\ufffd']:
099              (self.pasta / "save.json").write_text(conteudo, encoding="utf-8")
100              estado, erro = arquivos.carregar_jogo(self.pasta)
101              self.assertIsNone(estado)
102              self.assertTrue(erro)
```

Escreve vários conteúdos inválidos em UTF-8, tenta carregar e exige None com mensagem de erro para cada um.

### Teste rejeita save incoerente

Altera um campo de cada vez em uma cópia profunda: tiros, acertos, próximas posições, tamanho do tabuleiro ou nome. Exige reprovação da validação.

Linhas 104 a 106

```python
104      def test_rejeita_save_incoerente(self):
105          for campo, valor in [("tiros", 3), ("acertos", 99), ("tiros_computador", [[0, 0]]),
106                               ("jogador", [["N"]]), ("nome", "")]:
```

Define pares de campo/valor que tornam um estado incoerente: contador, acertos, próximos tiros, matriz ou nome.

Linhas 107 a 109

```python
107              estado = copy.deepcopy(self.estado)
108              estado[campo] = valor
109              self.assertFalse(jogo.validar_estado(estado))
```

Faz uma cópia independente para cada caso, altera apenas o campo escolhido e exige que validar_estado retorne False.

### Teste falha de gravacao preserva save anterior

Guarda os bytes de um save válido. patch.object faz Path.replace lançar PermissionError; exige retorno de falha e bytes antigos intactos. A falha é simulada, não exige mudar permissões reais.

Linhas 111 a 113

```python
111      def test_falha_de_gravacao_preserva_save_anterior(self):
112          arquivos.salvar_jogo(self.estado, self.pasta)
113          antes = (self.pasta / "save.json").read_bytes()
```

Cria um save válido e guarda seus bytes para comparar após uma falha simulada.

Linhas 114 a 115

```python
114          with patch.object(Path, "replace", side_effect=PermissionError("Sem permissão")):
115              sucesso, erro = arquivos.salvar_jogo(jogo.criar_estado("Outro"), self.pasta)
```

patch.object substitui temporariamente Path.replace por uma operação que lança PermissionError. Tenta salvar outro estado durante essa substituição.

Linhas 116 a 118

```python
116          self.assertFalse(sucesso)
117          self.assertTrue(erro)
118          self.assertEqual((self.pasta / "save.json").read_bytes(), antes)
```

Fora do patch, exige falha, mensagem de erro e conteúdo original do save preservado.

### Teste ranking acentos virgula e duplicacao

Monta um resultado final de exemplo, registra duas vezes e exige só uma linha. Confere nome com vírgula e acento, 50% de precisão e 1230 pontos. É um teste da persistência, não uma simulação completa dos tabuleiros.

Linhas 120 a 123

```python
120      def test_ranking_acentos_virgula_e_duplicacao(self):
121          self.estado.update(resultado="vitoria", acertos=6, tiros=12)
122          self.assertTrue(arquivos.registrar_resultado(self.estado, self.pasta)[0])
123          self.assertTrue(arquivos.registrar_resultado(self.estado, self.pasta)[0])
```

Monta diretamente um resultado de teste com seis acertos e doze tiros. Registra duas vezes o mesmo id e exige sucesso em ambas as chamadas.

Linhas 124 a 129

```python
124          ranking, erro = arquivos.ler_ranking(self.pasta)
125          self.assertFalse(erro)
126          self.assertEqual(len(ranking), 1)
127          self.assertEqual(ranking[0]["nome"], "Henrique, Capitão")
128          self.assertEqual(ranking[0]["precisao"], 50.0)
129          self.assertEqual(ranking[0]["pontos"], 1230)
```

Lê o ranking e exige ausência de erro, só um registro, nome preservado, 50% de precisão e 1230 pontos: 600 + 500 + 130.

### Teste ranking ordem e arquivo invalido

Insere três resultados e exige a ordem A, B, C. Substitui o CSV por cabeçalho inválido e confere que leitura e novo registro avisam o erro.

Linhas 131 a 133

```python
131      def test_ranking_ordem_e_arquivo_invalido(self):
132          for nome, tiros, acertos, resultado in [("B", 15, 6, "vitoria"), ("C", 20, 3, "derrota"),
133                                                  ("A", 10, 6, "vitoria")]:
```

Define três resultados sintéticos com nomes, tiros, acertos e resultado final.

Linhas 134 a 136

```python
134              estado = jogo.criar_estado(nome)
135              estado.update(tiros=tiros, acertos=acertos, resultado=resultado)
136              self.assertTrue(arquivos.registrar_resultado(estado, self.pasta)[0])
```

Para cada resultado, cria estado com id novo, atualiza os campos e exige sucesso na gravação.

Linhas 137 a 137

```python
137          self.assertEqual([r["nome"] for r in arquivos.ler_ranking(self.pasta)[0]], ["A", "B", "C"])
```

A compreensão extrai os nomes após ordenar; assertEqual exige A, B, C. Não compara diretamente os arquivos de texto.

Linhas 138 a 140

```python
138          (self.pasta / "ranking.csv").write_text("cabecalho errado\n", encoding="utf-8")
139          self.assertTrue(arquivos.ler_ranking(self.pasta)[1])
140          self.assertFalse(arquivos.registrar_resultado(estado, self.pasta)[0])
```

Sobrescreve o CSV temporário com cabeçalho inválido. Exige mensagem na leitura e falha ao tentar registrar sobre esse arquivo.

### Teste erros de leitura e txt

Simula PermissionError ao abrir arquivos e confere mensagens de erro nas três leituras. Depois cria um TXT válido e exige que ler_regras retorne o conteúdo e erro vazio.

Linhas 142 a 146

```python
142      def test_erros_de_leitura_e_txt(self):
143          with patch.object(Path, "open", side_effect=PermissionError("Sem permissão")):
144              self.assertTrue(arquivos.carregar_jogo(self.pasta)[1])
145              self.assertTrue(arquivos.ler_ranking(self.pasta)[1])
146              self.assertTrue(arquivos.ler_regras(self.pasta)[1])
```

Simula erro de permissão em Path.open. Para carregar_jogo, ler_ranking e ler_regras, exige mensagem não vazia na segunda posição do retorno.

Linhas 147 a 148

```python
147          (self.pasta / "regras.txt").write_text("Regras de teste", encoding="utf-8")
148          self.assertEqual(arquivos.ler_regras(self.pasta), ("Regras de teste", ""))
```

Após restaurar Path.open, escreve um TXT válido e compara o par texto/erro retornado.

### Teste menu salvar voltar carregar e vencer

Fornece entradas simuladas para percorrer o menu, errar entradas, salvar, voltar, carregar, vencer, consultar ranking e sair. Os patches redirecionam arquivos à pasta temporária; as lambdas adaptam os argumentos. Captura a saída, exige as mensagens e uma única linha no ranking.

Linhas 150 a 153

```python
150      def test_menu_salvar_voltar_carregar_e_vencer(self):
151          estado = self.estado
152          tiros = [f"{l + 1} {c + 1}" for l in range(5) for c in range(5)
153                   if estado["computador"][l][c] == jogo.NAVIO]
```

Usa o estado preparado e converte as coordenadas reais de navios para strings de 1 a 5, que serão digitadas pelo teste.

Linhas 154 a 154

```python
154          entradas = ["x", "1", "", "Henrique", "abc", "s", "m", "s", "2"] + tiros + ["3", "4"]
```

Monta a sequência de entradas: opção inválida, novo jogo, nome inválido, nome válido, tiro inválido, salvar, menu, confirmação, carregar, tiros vencedores, ranking e sair.

Linhas 155 a 155

```python
155          with patch("builtins.input", side_effect=entradas), \
```

patch substitui input e fornece uma entrada da lista a cada chamada. A barra invertida no fim da linha continua o mesmo comando with na linha seguinte.

Linhas 156 a 156

```python
156                  patch("main.criar_estado", return_value=estado), \
```

Substitui a criação da partida pelo estado conhecido para que as coordenadas calculadas correspondam ao tabuleiro usado.

Linhas 157 a 160

```python
157                  patch("main.salvar_jogo", side_effect=lambda e: arquivos.salvar_jogo(e, self.pasta)), \
158                  patch("main.carregar_jogo", side_effect=lambda: arquivos.carregar_jogo(self.pasta)), \
159                  patch("main.registrar_resultado", side_effect=lambda e: arquivos.registrar_resultado(e, self.pasta)), \
160                  patch("main.ler_ranking", side_effect=lambda: arquivos.ler_ranking(self.pasta)), \
```

As lambdas são pequenas funções adaptadoras: recebem o estado quando necessário e chamam a persistência real com a pasta temporária. Cada barra final mantém todos os patches no mesmo with.

Linhas 161 a 162

```python
161                  redirect_stdout(io.StringIO()) as saida:
162              main.main()
```

Acrescenta a captura da saída e executa o main real com todas as substituições ativas. Ao sair do with, elas são restauradas.

Linhas 163 a 165

```python
163          texto = saida.getvalue()
164          for esperado in ["Opção inválida", "Partida salva", "Você venceu!", "1290 pontos", "Até a próxima!"]:
165              self.assertIn(esperado, texto)
```

Obtém o texto capturado e exige a presença das mensagens esperadas, incluindo vitória, ranking e saída.

Linhas 166 a 166

```python
166          self.assertEqual(len(arquivos.ler_ranking(self.pasta)[0]), 1)
```

Confere que a execução inteira produziu exatamente um registro no ranking temporário.

Linhas 169 a 170

```python
169  if __name__ == "__main__":
170      unittest.main()
```

Permite executar este arquivo diretamente com unittest.main(). Na descoberta por unittest, o bloco não é chamado automaticamente.

## Perguntas para treinar

**Por que dividir em quatro arquivos?**

Para separar responsabilidades. main coordena; regras manipula a lógica; interface cuida de input e print; persistencia cuida de arquivos. Isso permite testar regras sem interação com teclado e mudar mensagens sem reescrever a regra.

**Por que não usar [["~"] * 5] * 5?**

A multiplicação externa repetiria a referência da mesma lista. Alterar uma linha mudaria a casa correspondente nas outras. A compreensão cria cinco listas distintas; há um teste para isso.

**Por que validar duas vezes um tiro?**

interpretar_jogada trata texto do usuário e usa coordenadas de 1 a 5. jogar_rodada protege a regra quando alguém a chama diretamente, inclusive em testes, usando índices de 0 a 4.

**Por que o computador não repete tiros?**

As 25 posições são embaralhadas uma vez. Cada disparo remove uma posição com pop. Como ela sai da lista, não pode ser usada novamente naquela partida.

**O computador usa inteligência artificial?**

Não. Ele segue uma sequência aleatória sem consultar os navios para escolher o alvo. Não há estratégia de perseguir navios parcialmente atingidos.

**Por que o programa não dá um tiro extra após o último acerto?**

A vitória é conferida antes do disparo do computador e provoca um return imediato. Isso define uma ordem de turnos sem empate.

**Qual a diferença entre validar e alterar?**

interpretar_jogada e validar_estado examinam dados sem mudar tabuleiros. atirar e jogar_rodada fazem alterações. Separar essas tarefas ajuda a rejeitar entradas antes de mudar o estado.

**Por que usar JSON para salvar?**

O estado tem dicionários, listas, strings e números aninhados, que JSON representa. CSV é mais adequado ao ranking porque cada resultado é um registro com as mesmas colunas. TXT basta para o texto das regras.

**O JSON conserva tuplas?**

Não: tuplas são gravadas como arrays e voltam como listas. O código aceita ambas para coordenadas. No teste de save, comparar json.dumps dos dois estados normaliza essa diferença.

**Para que salvar os próximos tiros do computador?**

Para conservar a ordem já sorteada. Se gerasse outra lista ao carregar, a mesma partida passaria a ter uma sequência diferente.

**Como evita registros repetidos no ranking?**

A partida recebe um UUID ao ser criada. registrar_resultado procura esse id no CSV antes de escrever. Se já existir, considera a operação atendida e conserva o primeiro registro. Não bloqueia duas partidas diferentes do mesmo nome.

**Como calcula 1290 pontos?**

Seis acertos em seis tiros: 6 × 100 + 500 + (25 − 6) × 10 = 1290. A precisão é 6 ÷ 6 × 100 = 100%. Com seis acertos em doze tiros, são 1230 pontos e 50%.

**O que a validação de save não garante?**

Ela confere estrutura, símbolos, contadores e coordenadas pendentes, mas não prova que os navios originais formavam exatamente segmentos de 3, 2 e 1 casas nem autentica o arquivo contra edição manual. Não descreva essa validação como proteção completa contra fraude.

**Há alguma fragilidade conhecida nos arquivos?**

O save usa arquivo temporário antes da substituição. O ranking usa append direto e não implementa transação ou trava para processos simultâneos. O projeto foi pensado para uma pessoa jogando em uma instância, com pasta gravável.

**Por que usa type(x) is int e não apenas isinstance?**

Porque bool é subclasse de int em Python. Aqui o validador quer rejeitar True e False como contadores ou índices, então exige exatamente int.

**Por que sum, any e all?**

sum acumula contagens; any pergunta se existe pelo menos um caso; all exige que todos passem. Por exemplo, perdeu usa not any para verificar ausência total de navio intacto.

**O que significa o número negativo no lambda do ranking?**

Como a ordenação padrão é crescente, -pontos faz os maiores pontos aparecerem primeiro. Os critérios seguintes continuam crescentes: menos tiros e data anterior.

**É possível mudar só TAMANHO para ampliar o jogo?**

Não é suficiente para uma mudança completa. Algumas validações do ranking usam o limite literal 25 e a interface inclui mensagens com 5 × 5. Seria necessário revisar essas dependências e os testes.

**Por que constantes globais e não uma variável global para a partida?**

As constantes padronizam regras e símbolos. A partida é passada como argumento, o que torna as dependências visíveis e permite criar estados diferentes nos testes.

**Quais são as dependências para rodar?**

Python 3 e Colorama 0.4.6. requirements.txt informa a versão ao pip. No README do ZIP, py -X utf8 main.py ativa UTF-8 para reduzir dependência da configuração regional. No Linux ou macOS, normalmente usa-se python3 em vez de py.

**Quatorze testes provam que não há bugs?**

Não. Eles verificam cenários escolhidos, incluindo 100 partidas com sementes distintas e falhas simuladas. São evidência útil, mas não cobrem todos os arquivos, configurações ou estados possíveis.

## Exercícios rápidos com resposta

**Entrada 0 1**

É recusada antes de acessar o tabuleiro; não há tiro nem mudança de contador.

**Entrada S com espaços nas pontas**

strip e lower produzem s; retorna ("s", "") e aciona o salvamento.

**Entrada 2 4 pela segunda vez**

Converte para (1, 3), encontra X ou o e retorna None com a mensagem de repetição.

**Derrota com três acertos**

A pontuação é 300. Os bônus de vitória não se aplicam.

**Zero tiros**

calcular_precisao retorna 0.0 sem dividir por zero.

**Último elemento da lista igual a (3, 1)**

pop retira (3, 1); o computador ataca a posição apresentada como linha 4, coluna 2.

**Mesmo save carregado e vencido duas vezes**

O id permanece o mesmo; o ranking conserva o primeiro registro.

**Arquivo CSV ausente**

ler_ranking devolve ([], ""); na primeira gravação, cria arquivo e cabeçalho.

**Arquivo CSV com cabeçalho errado**

ler_ranking devolve erro e registrar_resultado não continua a gravação.

**Quer explicar qualquer função em vinte segundos**

Diga seu objetivo, cite os parâmetros, descreva o retorno e indique o efeito no estado ou nos arquivos. Depois escolha uma linha para mostrar como isso acontece.

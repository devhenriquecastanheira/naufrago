Entendendo o código do Náufrago

Guia simples para Henrique e Fábio

Comece pela ideia do jogo. Depois veja qual função cuida de cada tarefa. Não é preciso decorar o arquivo inteiro: o objetivo é conseguir acompanhar o que acontece em uma partida.

## A ideia principal

O programa guarda dois tabuleiros: o seu e o do computador. Você escolhe uma casa. O jogo verifica se existe um navio ali, marca o resultado e dá a vez ao computador. Isso se repete até alguém atingir as seis partes da frota adversária.

## Quatro arquivos dividem o trabalho

**main.py** organiza o menu e chama as outras partes do jogo.

**regras.py** decide se uma jogada vale, se acertou e se alguém venceu.

**interface.py** mostra as informações na tela e lê respostas do jogador.

**persistencia.py** salva e lê os arquivos da partida e do ranking.

## Três palavras para começar

**Função** é um bloco de instruções com uma tarefa. atirar, por exemplo, resolve um disparo.

**Variável** é um nome usado para guardar uma informação. tiros guarda a quantidade de disparos do jogador.

**Estado** é o conjunto de informações da partida naquele momento: tabuleiros, nome, tiros, acertos e resultado.

Como estudar: leia uma página por vez. Explique o exemplo sem olhar. Se travar, releia a frase “Você pode explicar assim”. As páginas finais trazem os testes e dois trechos explicados linha por linha.

## Do menu até a sua primeira jogada

Imagine que você escolheu “Novo jogo”, escreveu Henrique e depois digitou 2 4. Estes são os passos:

1. O programa monta os dois tabuleiros e sorteia os navios.

2. Ele mostra a partida e espera sua resposta.

3. Ele confere se 2 4 é uma posição permitida e ainda não usada.

4. Ele marca o tiro. Se você ainda não venceu, o computador também atira.

5. Ele mostra os resultados e espera a próxima jogada.

### main

main.py · começa na linha 45

É a função que organiza o início e o menu. Conforme a opção escolhida, começa uma partida, carrega um save, mostra ranking ou regras, ou encerra o programa.

**Exemplo:** A opção 1 pede seu nome e começa uma partida nova.

**Você pode explicar assim:** “A main coordena o menu e chama a função necessária para cada opção.”

### criar_estado

regras.py · começa na linha 46

Recebe o nome e prepara uma partida nova. Cria os tabuleiros com navios, zera tiros e acertos e sorteia a ordem dos tiros do computador. Entrega todas essas informações juntas.

**Exemplo:** No início, Henrique tem zero tiros e a partida está em andamento.

**Você pode explicar assim:** “Ela monta os dados iniciais da partida.”

### jogar

main.py · começa na linha 13

Recebe os dados da partida e mantém o jogo acontecendo. Lê tiros e comandos, chama as regras e mostra os resultados. Ao terminar, mostra os pontos e tenta registrar o ranking.

**Exemplo:** Quando você digita S, essa função chama salvar_jogo.

**Você pode explicar assim:** “Ela controla a partida enquanto eu jogo.”

## Como o tabuleiro e os navios são montados

### criar_tabuleiro

regras.py · começa na linha 15

Cria e entrega um tabuleiro vazio. O tamanho padrão é cinco linhas e cinco colunas. Cada casa começa com ~, que representa água.

**Exemplo:** Antes de colocar os navios, existem 25 casas de água.

**Você pode explicar assim:** “Ela cria a grade onde a partida vai acontecer.”

### posicoes_disponiveis

regras.py · começa na linha 20

Recebe um tabuleiro e o tamanho de um navio. Procura todos os lugares em que esse navio cabe, na horizontal ou vertical, sem sair da grade nem ocupar outro navio. Entrega uma lista dessas opções.

**Exemplo:** Um navio de três casas não cabe começando na última coluna e seguindo para a direita.

**Você pode explicar assim:** “Ela procura lugares válidos para colocar um navio.”

### posicionar_navios

regras.py · começa na linha 37

Recebe um tabuleiro. Para cada navio de tamanho 3, 2 e 1, escolhe ao acaso uma posição disponível e marca suas casas com N. Altera e devolve esse tabuleiro.

**Exemplo:** O navio de três casas ocupa três posições seguidas.

**Você pode explicar assim:** “Ela sorteia onde os navios ficam, sem sobrepor um ao outro.”

### Como isso aparece no código

Uma lista guarda vários valores. O tabuleiro é uma lista de linhas, e cada linha também é uma lista. Por isso aparecem dois pares de colchetes em tabuleiro[linha][coluna]: primeiro escolhemos a linha, depois a casa dentro dela.

Os símbolos são: ~ para água ainda não atacada, N para navio intacto, X para acerto e o para um tiro na água.

## O que acontece quando você atira

### interpretar_jogada

regras.py · começa na linha 62

Recebe o que foi digitado e o tabuleiro adversário. Aceita S e M ou confere os dois números. Recusa texto errado, posição fora da grade e tiro repetido. Entrega a ação e uma mensagem de erro, que fica vazia quando está tudo certo.

**Exemplo:** 2 4 vira a posição interna (1, 3), porque Python conta as posições a partir de zero.

**Você pode explicar assim:** “Ela confere e traduz a entrada antes de deixar a jogada acontecer.”

### atirar

regras.py · começa na linha 80

Recebe o tabuleiro que será atacado, a linha e a coluna. Se a casa contém N, troca por X; caso contrário, coloca o. Devolve True para acerto ou False para água.

**Exemplo:** Se a casa escolhida tinha um navio, ela passa de N para X.

**Você pode explicar assim:** “Ela marca o disparo e informa se acertou.”

### perdeu

regras.py · começa na linha 86

Recebe um tabuleiro e verifica se ainda existe algum N. Devolve True se não restou nenhuma parte intacta de navio; caso contrário, False.

**Exemplo:** Quando as seis partes foram atingidas, aquele lado perdeu.

**Você pode explicar assim:** “Ela verifica se ainda existe alguma parte de navio sem ser atingida.”

### jogar_rodada

regras.py · começa na linha 90

Recebe a partida e a posição do tiro. Confere a jogada, executa seu disparo e atualiza os contadores. Se você venceu, encerra a rodada ali. Senão, executa o tiro do computador e verifica se você perdeu. Entrega os resultados dos disparos.

**Exemplo:** No sexto acerto, você vence e o computador não ganha um tiro extra.

**Você pode explicar assim:** “Ela organiza os dois disparos de uma rodada e verifica o fim da partida.”

## Pontos precisão e conferência da partida

### calcular_pontos

regras.py · começa na linha 116

Recebe a partida e entrega sua pontuação. Cada acerto vale 100 pontos. Uma vitória acrescenta 500 pontos e mais 10 por casa adversária que você não precisou atacar.

**Exemplo:** Se vencer com seis tiros: 600 pelos acertos + 500 pela vitória + 190 pelas 19 casas restantes = 1290.

**Você pode explicar assim:** “Ela recompensa os acertos e dá um bônus por vencer com menos tiros.”

### calcular_precisao

regras.py · começa na linha 124

Recebe a partida e calcula a porcentagem dos seus tiros que acertaram. Se você ainda não atirou, devolve zero.

**Exemplo:** Três acertos em seis tiros significam 50% de precisão.

**Você pode explicar assim:** “Ela mostra a proporção de acertos em relação aos tiros.”

### validar_estado

regras.py · começa na linha 130

Recebe os dados de uma partida e confere se têm o formato esperado e se os números combinam com os tabuleiros. Também confere os tiros que o computador ainda pode usar. Devolve True se os dados passam nessas verificações ou False se não passam.

**Exemplo:** Um tabuleiro com uma linha só é recusado: o jogo espera cinco.

**Você pode explicar assim:** “Ela confere os dados antes de salvar ou continuar uma partida.”

### O que significa True ou False

São valores que representam sim e não. Quando atirar devolve True, significa “sim, acertou”. Quando validar_estado devolve False, significa “não, esses dados não passaram na conferência”.

A conferência não garante que ninguém editou o save manualmente. Ela encontra os problemas que o código foi programado para verificar.

## Como o programa conversa com o jogador

### preparar_terminal

interface.py · começa na linha 8

Prepara o console do Windows para interpretar as cores usando a biblioteca Colorama. Não recebe dados da partida.

**Exemplo:** Ajuda o terminal a mostrar a cor dos símbolos.

**Você pode explicar assim:** “Ela prepara o terminal para as cores do jogo.”

### colorir

interface.py · começa na linha 12

Recebe um texto e uma cor. Entrega esse texto com os comandos de cor e de retorno à cor normal. Não imprime sozinha.

**Exemplo:** O título pode ser mostrado em ciano sem deixar todo o texto seguinte nessa cor.

**Você pode explicar assim:** “Ela prepara um texto colorido para ser exibido.”

### ler_opcao

interface.py · começa na linha 16

Recebe uma pergunta e as respostas permitidas. Repete a pergunta enquanto a resposta for inválida. Devolve a opção aceita.

**Exemplo:** Se a pergunta aceita s ou n e você digita x, ela pergunta de novo.

**Você pode explicar assim:** “Ela só aceita uma das opções previstas.”

### ler_nome

interface.py · começa na linha 24

Pede um nome, ajusta os espaços e aceita de 1 a 30 caracteres visíveis. Devolve o nome aceito.

**Exemplo:** Uma resposta vazia faz o programa pedir o nome novamente.

**Você pode explicar assim:** “Ela lê e confere o nome do jogador.”

### mostrar_menu

interface.py · começa na linha 32

Escreve as cinco opções do menu e usa ler_opcao para obter uma escolha válida. Devolve essa escolha.

**Exemplo:** Ela mostra “1 - Novo jogo”; quem decide o que fazer com o 1 é a main.

**Você pode explicar assim:** “Ela apresenta o menu e devolve a escolha do jogador.”

## Como a partida aparece na tela

### mostrar_tabuleiro

interface.py · começa na linha 38

Recebe um tabuleiro e o mostra com números e cores. Pode esconder os navios intactos, exibindo água no lugar deles. Isso muda apenas a aparência na tela.

**Exemplo:** Você vê seus próprios navios, mas não vê os navios intactos do adversário.

**Você pode explicar assim:** “Ela desenha o tabuleiro no terminal e pode esconder os navios.”

### mostrar_partida

interface.py · começa na linha 46

Recebe a partida e mostra nome, tiros, acertos, precisão e os dois tabuleiros. Normalmente esconde os navios adversários. Ao final, pode revelá-los.

**Exemplo:** Depois de um tiro, você consegue ver a nova marca e os contadores.

**Você pode explicar assim:** “Ela reúne as informações da partida na tela.”

### mostrar_resultados

interface.py · começa na linha 56

Recebe os resultados de uma rodada e escreve se você acertou ou errou. Se o computador atirou, também mostra a posição e o resultado do disparo dele.

**Exemplo:** A mensagem “Você acertou um navio!” explica o que acabou de acontecer.

**Você pode explicar assim:** “Ela transforma os resultados dos tiros em mensagens para o jogador.”

### mostrar_ranking

interface.py · começa na linha 64

Recebe os resultados já ordenados e exibe até os dez primeiros. Se a lista estiver vazia, informa que ainda não há partidas registradas.

**Exemplo:** Mostra nome, pontos, vitória ou derrota e outras informações.

**Você pode explicar assim:** “Ela mostra a lista dos melhores resultados.”

### Exibir e mudar são tarefas diferentes

mostrar_tabuleiro apenas mostra as casas. Quem troca N por X é atirar. Separar essas tarefas ajuda a entender onde cada comportamento acontece.

## Como salvar e continuar depois

Enquanto o jogo está aberto, a partida fica na memória do programa. Para continuar depois de fechar, é necessário gravar essas informações em um arquivo. É isso que chamamos de salvar.

### salvar_jogo

persistencia.py · começa na linha 16

Recebe a partida, confere os dados e os escreve primeiro em save.tmp. Só depois de terminar essa escrita substitui save.json. Devolve se deu certo e uma mensagem de erro caso tenha falhado.

**Exemplo:** Você digita S e o jogo grava a situação atual para continuar depois.

**Você pode explicar assim:** “Ela guarda a partida em arquivo e avisa se conseguiu salvar.”

### carregar_jogo

persistencia.py · começa na linha 31

Abre save.json, lê os dados e os confere. Se estiverem válidos, devolve a partida. Se o arquivo estiver ausente ou houver outro erro tratado, devolve uma mensagem explicando a falha.

**Exemplo:** Ao escolher “Carregar jogo”, os tiros e as posições anteriores voltam.

**Você pode explicar assim:** “Ela recupera a partida salva para continuar de onde paramos.”

### O que é JSON

É uma forma de escrever dados organizados em um arquivo de texto. No nosso jogo, ele guarda o nome, os dois tabuleiros, os contadores e as outras informações da partida.

### Por que existe save.tmp

É um arquivo temporário. O programa escreve a nova partida nele antes de substituir o save anterior. Assim, uma falha durante essa escrita não apaga primeiro o save que já existia.

Existe um único espaço de save. Salvar uma partida nova substitui a anterior. S salva; M volta ao menu depois da confirmação e não salva automaticamente.

## Como o ranking e as regras usam arquivos

### ler_ranking

persistencia.py · começa na linha 44

Abre ranking.csv, confere as informações e ordena os resultados: mais pontos primeiro; no empate, menos tiros; depois, data anterior. Devolve a lista e uma mensagem de erro, se houver.

**Exemplo:** Uma partida de 1290 pontos aparece antes de uma de 1230.

**Você pode explicar assim:** “Ela lê e organiza o ranking que será mostrado.”

### registrar_resultado

persistencia.py · começa na linha 71

Recebe uma partida concluída e grava seu resultado no ranking. Antes, confere se aquela mesma partida já está registrada. Devolve se a operação deu certo e uma mensagem de erro quando necessário.

**Exemplo:** Carregar e terminar novamente o mesmo save não deve criar uma segunda entrada para a mesma partida.

**Você pode explicar assim:** “Ela registra o resultado final sem duplicar a mesma partida.”

### ler_regras

persistencia.py · começa na linha 102

Lê o texto de regras.txt e o entrega para o programa mostrar. Também devolve uma mensagem caso não consiga ler o arquivo.

**Exemplo:** Ao escolher a opção 5, o programa mostra o texto desse arquivo.

**Você pode explicar assim:** “Ela busca as instruções do jogo no arquivo de regras.”

### Qual arquivo guarda cada coisa

**save.json** uma partida em andamento, para continuar depois.

**ranking.csv** resultados de partidas concluídas. CSV é texto organizado em linhas e colunas.

**regras.txt** as instruções que o jogador pode consultar no menu.

Cada partida recebe um identificador próprio, chamado id. Ele permite distinguir duas partidas da mesma pessoa e reconhecer uma partida que já entrou no ranking.

## Como explicar os testes ao professor

Um teste executa uma situação e compara o resultado com o que deveria acontecer. Se houver diferença, ele aponta uma falha. O projeto tem 14 testes automatizados; um deles simula 100 partidas.

**Tiro repetido** o teste atira numa casa e tenta atirar nela de novo. Espera uma recusa e confere que a segunda tentativa não alterou a partida.

**Salvar e carregar** o teste salva, carrega e faz a próxima jogada. Confere se a partida retomada se comporta como a original.

**Vitória** o teste atinge as seis partes adversárias e confere vitória, pontuação e ausência de um tiro extra do computador.

**Arquivos com problema** alguns testes usam dados inválidos e simulam falhas de leitura ou gravação. Conferem se o programa avisa do erro.

**O que dizer** “Os testes conferem regras e situações de erro automaticamente. Eles ajudam a encontrar problemas, mas não provam que o jogo não tem nenhum bug.”

### Respostas curtas para treinar

**Por que separar os arquivos?** “Para cada parte ter uma responsabilidade: menu, regras, tela e arquivos.”

**Por que o computador não repete tiros?** “Ele começa com uma lista das 25 casas, embaralhada. A cada tiro, retira uma casa dessa lista.”

**O que é pop?** “É o comando que pega e remove um item da lista. Aqui, ele retira o próximo tiro do computador.”

**O que são try e except?** “try tenta executar uma operação. except diz o que fazer se acontecer um dos erros previstos, como não conseguir abrir um arquivo.”

**O computador sabe onde estão meus navios?** “Ele escolhe os tiros pela lista sorteada, sem olhar os navios para escolher a casa.”

Para rodar os testes no repositório: py -m unittest discover -s tests -v. Eles usam dados de teste separados dos arquivos pessoais do jogo.

## Duas funções pequenas linha por linha

Leia cada linha como uma instrução. def começa uma função. O texto dentro dos parênteses indica as informações que ela recebe. return entrega uma resposta e encerra aquela função.

### Um disparo em regras py

80  def atirar(tabuleiro, linha, coluna):

Cria a função atirar. Ela precisa saber qual tabuleiro atacar e qual casa usar.

81      acertou = tabuleiro[linha][coluna] == NAVIO

Olha a casa e pergunta se ela contém navio. Guarda a resposta, True ou False, em acertou. == compara; = guarda um valor.

82      tabuleiro[linha][coluna] = ACERTO if acertou else ERRO

Se acertou, escreve X na casa. Senão, escreve o. Aqui a função muda o tabuleiro.

83      return acertou

Entrega a resposta: acertou ou não acertou. Quem chamou a função pode usar essa informação.

### A porcentagem de acertos em regras py

124 def calcular_precisao(estado):

Recebe as informações da partida para consultar tiros e acertos.

125     if estado["tiros"] == 0:
126         return 0.0

Se ainda não houve tiro, devolve zero e para aqui. Isso evita dividir por zero.

127     return round(100.0 * estado["acertos"] / estado["tiros"], 1)

Calcula acertos divididos por tiros, multiplicados por 100. round com 1 arredonda para uma casa decimal. Três acertos em seis tiros dão 50,0%.

### Quando precisar de uma linha específica

O arquivo GUIA_DO_CODIGO.docx, na mesma pasta, continua disponível como consulta completa das linhas e dos testes. Use primeiro este guia simples; procure o detalhado quando surgir uma dúvida específica.

Treino final: escolha uma função e explique o que ela faz usando um exemplo de jogada. Depois aponte uma linha do código que realiza essa tarefa.

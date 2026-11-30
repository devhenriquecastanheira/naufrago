# Roteiro de 10 minutos do Náufrago

Autores: Henrique Cesar da Silva Castanheira e Fábio Barbosa Freitas.

Fábio: 00:00 a 05:00, slides 1 a 5, jogo e demonstração. Henrique: 05:00 a 10:00, slides 6 a 10, código, arquivos e testes. Uma única troca de apresentador. Demonstração em apenas um terminal, sem partida preparada. Ensaiem com cronômetro; perguntas ficam depois. Consulte PREPARACAO.md antes de começar.

## Slide 1 — Náufrago

**Fábio — 00:00 a 00:45 (45 s)**

**Ação:** Deixe a capa projetada. Fábio apresenta a dupla e conduz os primeiros cinco minutos.

**Fala:**

Olá, professor e colegas. Eu sou Fábio Barbosa Freitas e apresento o Náufrago com Henrique Cesar da Silva Castanheira. Nosso projeto é um jogo de batalha naval em Python, executado pelo terminal. O jogador enfrenta o computador e tenta destruir a frota adversária antes de perder a própria. A proposta foi aplicar os conteúdos da disciplina em um jogo pequeno, com regras fáceis de acompanhar. Nos primeiros cinco minutos, eu vou explicar as regras e mostrar uma partida. Depois, o Henrique vai apresentar a organização do código, os arquivos e os testes.

## Slide 2 — O campo de batalha

**Fábio — 00:45 a 01:40 (55 s)**

**Ação:** Aponte as linhas, as colunas e os três tamanhos de navio. Ainda não abra o terminal.

**Fala:**

Cada participante tem um tabuleiro com cinco linhas e cinco colunas. A frota possui três navios, que ocupam três, duas e uma casa, totalizando seis partes. O programa sorteia as posições na horizontal ou na vertical, sem sobrepor os navios. Os navios do computador ficam escondidos durante a partida. O jogador começa, e cada lado faz um disparo por rodada, mesmo quando acerta. Para atacar, basta informar a linha e a coluna, com números de um a cinco. Vence quem atingir primeiro as seis partes da frota adversária. O posicionamento automático permite começar rapidamente, sem uma etapa inicial de montagem do tabuleiro.

## Slide 3 — Uma rodada

**Fábio — 01:40 a 02:20 (40 s)**

**Ação:** Acompanhe o fluxo da esquerda para a direita e explique o caminho das entradas inválidas.

**Fala:**

A rodada começa com a entrada de uma coordenada, como dois e quatro. Antes de disparar, o jogo verifica se são dois números, se estão dentro do tabuleiro e se essa posição já foi atacada. Uma entrada inválida pede uma nova tentativa e não gasta a vez. Quando a entrada é válida, o jogo registra acerto ou água. Se a partida continuar, o computador faz seu disparo. O X representa acerto e a letra o representa água. Agora vou mostrar esse fluxo no próprio jogo.

## Slide 4 — Jogo ao vivo

**Fábio — 02:20 a 04:20 (120 s)**

**Ação:** Use somente uma janela do terminal, já com o menu de main.py aberto. Digite 1, Dupla Naufrago, 2 4 e novamente 2 4. Depois digite S, M, s e 2. Mostre o mesmo tabuleiro e o contador de tiros após carregar. Termine com M, s e 4, e volte aos slides. Reserve cerca de 60 segundos do intervalo para executar e mostrar os comandos. Não é necessário terminar a partida.

**Fala:**

Vou escolher novo jogo e informar o nome da nossa dupla. O primeiro tabuleiro mostra a nossa frota. O segundo mostra os ataques ao computador, mas mantém escondidos os navios que ainda não foram atingidos. Vou atacar a linha dois, coluna quatro. O programa informa o resultado e faz a jogada do computador. Agora vou repetir a mesma coordenada. Como essa casa já foi atacada, a entrada é recusada e o contador não aumenta. Para guardar o progresso, digito S. Em seguida, volto ao menu e escolho carregar. Podemos comparar: os tabuleiros e o número de tiros são os mesmos. A demonstração termina aqui; não precisamos concluir uma partida inteira para mostrar como jogar e recuperar o progresso.

## Slide 5 — Pontuação e ranking

**Fábio — 04:20 a 05:00 (40 s)**

**Ação:** Volte aos slides. Explique a fórmula sem tentar obter uma vitória ao vivo. Ao terminar, faça a única passagem de fala para Henrique, em 05:00.

**Fala:**

Quando a partida termina, o jogo calcula a pontuação. Cada acerto vale cem pontos. Uma vitória acrescenta quinhentos e mais dez para cada posição que não precisou ser atacada. Assim, vencer com menos tiros gera uma pontuação maior. O ranking guarda nome, pontos, precisão e data, e pode ser consultado pelo menu. Ele só recebe o resultado quando a partida termina, por isso a nossa demonstração curta não gerou uma nova entrada. Com isso, vimos as principais funções do jogo. Agora o Henrique vai mostrar como elas foram implementadas.

## Slide 6 — Organização do código

**Henrique — 05:00 a 06:00 (60 s)**

**Ação:** Henrique assume a partir de 05:00 e permanece até o encerramento. Use o diagrama; não abra pastas durante a fala.

**Fala:**

A partir daqui, vou explicar a implementação. O programa está dividido em quatro módulos principais. O main coordena o menu e o andamento da partida: ele recebe as opções e chama as funções necessárias. O módulo regras concentra o posicionamento dos navios, os tiros, a vitória e a pontuação. A interface cuida das mensagens, da leitura das opções e da exibição dos tabuleiros, usando a biblioteca externa Colorama para as cores. A persistência reúne as operações com arquivos. Essa divisão ajuda a localizar cada responsabilidade. Se quisermos mudar a aparência do tabuleiro, olhamos a interface; se quisermos mudar a conta dos pontos, olhamos as regras. As funções recebem o estado da partida como argumento.

## Slide 7 — Dados da partida

**Henrique — 06:00 a 07:00 (60 s)**

**Ação:** Relacione a matriz à coordenada e ao dicionário. O desenho é uma representação dos dados, não uma nova execução do jogo.

**Fala:**

As estruturas de dados representam elementos diferentes da partida. O tabuleiro é uma lista de listas: cada lista interna corresponde a uma linha, e dois índices permitem acessar uma casa. A interface recebe números de um a cinco, mas o código converte esses valores para índices de zero a quatro. Uma coordenada pode ser representada por uma tupla, agrupando linha e coluna. Já o estado é um dicionário que reúne nome, tabuleiros, tiros, acertos e resultado. Esse dicionário circula entre os módulos e também serve de base para salvar. Usamos compreensão de listas para construir o tabuleiro e gerar as coordenadas disponíveis. Assim, conseguimos relacionar diretamente o que aparece no terminal com a informação manipulada pelo programa.

## Slide 8 — A vez do computador

**Henrique — 07:00 a 08:05 (65 s)**

**Ação:** Explique o trecho de código em três passos: gerar posições, embaralhar e retirar uma posição. Não execute código durante a explicação.

**Fala:**

A lógica do computador usa uma lista com todas as vinte e cinco coordenadas possíveis. Os dois laços da compreensão de listas combinam cada linha com cada coluna. Depois, random.shuffle embaralha essa lista. A cada rodada, pop retira uma posição e devolve seus dois valores, usados como linha e coluna do disparo. Como a coordenada sai da lista, ela não pode ser escolhida novamente. O computador não consulta a localização dos navios para decidir onde atacar: a ordem foi sorteada no início. Essa solução é simples, evita repetição e facilita a persistência. Quando salvamos a partida, guardamos também as posições restantes na ordem atual. Ao carregar, o computador continua aquela sequência, sem refazer o sorteio. É um exemplo de estrutura de dados resolvendo uma regra do jogo.

## Slide 9 — Arquivos e validação

**Henrique — 08:05 a 09:10 (65 s)**

**Ação:** Aponte os três formatos. Relacione o JSON à demonstração de Fábio; não abra outro terminal nem arquivos durante a fala.

**Fala:**

O projeto trabalha com três formatos de arquivo. O JSON guarda o estado completo de uma partida, incluindo os tabuleiros, os contadores e os próximos tiros do computador. Existe um único espaço de salvamento, então salvar novamente substitui o save anterior. O CSV armazena o ranking, com uma linha de resultado por partida. Cada partida tem um identificador, usado para impedir que carregar o mesmo save e vencer de novo duplique aquele registro. O TXT contém as regras consultadas no menu. Antes de aceitar um save, o programa verifica se os tabuleiros, contadores e posições disponíveis são coerentes. Também usamos try e except para tratar problemas de leitura e gravação. Se o arquivo estiver ausente ou inválido, o jogo mostra uma mensagem, em vez de encerrar sem explicação.

## Slide 10 — Testes e próximos passos

**Henrique — 09:10 a 10:00 (50 s)**

**Ação:** Encerre próximo de 10:00. Deixe este slide visível para perguntas. Não rode os testes durante a apresentação.

**Fala:**

A versão apresentada passou por quatorze testes automáticos. Um deles simula cem partidas completas, cobrindo vitória e derrota. Outros verificam entradas inválidas, tiros repetidos, pontuação e operações com arquivos. Também há um teste que percorre o menu, salva, carrega e consulta o ranking. Esses testes ajudam a detectar falhas, e o ensaio da demonstração complementa essa verificação. Como melhorias futuras, podemos permitir posicionamento manual dos navios, níveis de dificuldade e modo para duas pessoas. Essas ideias ainda não fazem parte da versão atual. O Náufrago reúne funções, estruturas de dados, arquivos e validação em um jogo de terminal. Obrigado pela atenção. Eu e o Fábio estamos à disposição para perguntas.

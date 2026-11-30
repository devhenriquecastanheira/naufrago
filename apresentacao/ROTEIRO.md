# Roteiro de 10 minutos do Náufrago

Autores: Henrique Cesar da Silva Castanheira e Fábio Barbosa Freitas.

Tempo planejado: 5 minutos para cada um, incluindo demonstrações. Ensaiem com cronômetro; perguntas ficam depois. Consulte PREPARACAO.md antes de começar.

## Slide 1 — Náufrago

**Henrique — 00:00 a 00:45 (45 s)**

**Ação:** Deixe a capa projetada. Apresente os dois integrantes e olhe para a turma.

**Fala:**

Olá, professor e colegas. Eu sou Henrique Cesar da Silva Castanheira e apresento o Náufrago com Fábio Barbosa Freitas. Nosso projeto é um jogo de batalha naval em Python, executado pelo terminal. O jogador enfrenta o computador e tenta destruir a frota adversária antes de perder a própria. A proposta foi reunir os conteúdos da disciplina em uma aplicação pequena, com regras fáceis de acompanhar. Vamos mostrar uma partida, salvar e recuperar o progresso, consultar o ranking e explicar como o código organiza tudo isso. O Fábio começa pelas regras.

## Slide 2 — A frota ocupa seis casas

**Fábio — 00:45 a 01:30 (45 s)**

**Ação:** Aponte para os tamanhos 3, 2 e 1 e para a matriz. Não abra o terminal ainda.

**Fala:**

Cada participante tem um tabuleiro com cinco linhas e cinco colunas. A frota possui três navios, que ocupam três, duas e uma casa, totalizando seis partes. O programa sorteia as posições na horizontal ou na vertical, sem sobrepor os navios. O jogador começa, e cada lado faz um disparo por rodada, mesmo quando acerta. Os navios do computador ficam escondidos. Vence quem atingir as seis partes da frota adversária primeiro. Para atacar, basta informar a linha e a coluna. Agora o Henrique vai mostrar como essas regras aparecem na tela.

## Slide 3 — Uma jogada no terminal

**Henrique — 01:30 a 02:40 (70 s)**

**Ação:** Mostre o slide por alguns segundos e alterne para o terminal demo_jogadas. Digite 1, o nome Dupla Náufrago, 2 4, novamente 2 4 e depois 0 1. Reserve cerca de 25 segundos para os comandos e a leitura da tela.

**Fala:**

Vou iniciar um novo jogo e informar o nome da nossa dupla. O tabuleiro de cima mostra a nossa frota. O de baixo mostra os ataques ao computador, mas esconde os navios ainda não atingidos. Vou atirar na linha dois, coluna quatro. O programa informa se houve acerto ou água e faz a jogada do computador. Um X significa acerto, e a letra o indica um tiro na água. Se eu repetir a mesma coordenada, o jogo pede outra posição. Uma linha fora do intervalo também é recusada. Essas entradas não gastam a vez e não encerram o programa. Agora vamos preservar esse progresso.

## Slide 4 — O save mantém a partida

**Fábio — 02:40 a 04:10 (90 s)**

**Ação:** Mostre o slide e volte ao mesmo terminal. Digite S, M, s e 2. Compare o número de tiros e os tabuleiros antes e depois. Se houver tempo, abra o save da cópia de demonstração em um editor. Reserve cerca de 30 segundos para essas ações.

**Fala:**

Para salvar, digito S entre as rodadas. O programa grava um arquivo JSON com o nome, os dois tabuleiros, os contadores e a sequência dos próximos tiros do computador. Agora volto ao menu e escolho carregar. A partida retorna ao ponto salvo, inclusive com as posições já atacadas. Guardar a sequência dos tiros evita que o carregamento refaça o sorteio do adversário. Existe somente um espaço de salvamento, então salvar novamente substitui o save anterior. Antes de aceitar o arquivo, o programa verifica os dados. Se o arquivo estiver ausente, inválido ou sem permissão de leitura, ele mostra uma mensagem. Essas operações usam try e except. A seguir, vamos mostrar o encerramento de uma partida.

## Slide 5 — A vitória também gera pontos

**Henrique — 04:10 a 05:10 (60 s)**

**Ação:** Alterne para o segundo terminal, demo_final. Diga que é um exemplo preparado. Digite 2 para carregar, 5 4 para vencer e 3 para mostrar o ranking. Reserve cerca de 15 segundos para os comandos. Volte ao slide com a conta.

**Fala:**

Para mostrar o final dentro do nosso tempo, vou abrir outra cópia do jogo, com uma partida de exemplo preparada perto da vitória. Falta acertar uma casa. Ao fazer esse último disparo, o programa anuncia a vitória e revela o tabuleiro. Nesse exemplo, foram seis acertos em seis tiros. Cada acerto vale cem pontos. A vitória acrescenta quinhentos, mais dez para cada posição não atacada. O total é mil duzentos e noventa pontos. O resultado entra no ranking em CSV, junto com nome, precisão e data. O identificador da partida impede que recarregar o mesmo save duplique o resultado.

## Slide 6 — Listas, tuplas e dicionários

**Fábio — 05:10 a 06:00 (50 s)**

**Ação:** Permaneça nos slides. Relacione cada exemplo de código ao que a turma acabou de ver.

**Fala:**

As estruturas de dados têm usos diferentes no jogo. O tabuleiro é uma lista de listas, porque precisamos acessar uma casa pela linha e pela coluna. Uma coordenada pode ser representada por uma tupla, como dois e quatro, agrupando os dois valores. Já o estado da partida é um dicionário. Ele reúne informações com nomes, como jogador, computador, tiros e acertos. Esse dicionário circula entre as funções e também serve de base para o salvamento. Usamos compreensão de listas para criar os tabuleiros e as coordenadas disponíveis. Assim, o código representa diretamente os elementos que aparecem durante uma partida.

## Slide 7 — Quatro módulos organizam o jogo

**Henrique — 06:00 a 07:00 (60 s)**

**Ação:** Aponte os quatro arquivos na ordem mostrada. Se o professor pedir, abra o projeto depois da apresentação, sem gastar este minuto navegando por pastas.

**Fala:**

O programa está dividido em quatro módulos principais. O main coordena o menu e o andamento da partida. O módulo regras concentra o posicionamento dos navios, os tiros, as condições de vitória e a pontuação. A interface cuida das mensagens, da leitura das opções e das cores, usando a biblioteca externa Colorama. A persistência reúne as operações de JSON, CSV e TXT. O arquivo TXT contém as regras consultadas no menu. Essa separação facilita localizar cada responsabilidade. Por exemplo, mudar a aparência do tabuleiro exige olhar a interface, enquanto mudar a conta dos pontos exige olhar as regras. As funções recebem o estado como argumento, em vez de depender de variáveis globais espalhadas.

## Slide 8 — O computador não repete tiros

**Fábio — 07:00 a 08:00 (60 s)**

**Ação:** Explique a compreensão de listas, depois random.shuffle e por último pop. O trecho do slide corresponde às operações existentes em regras.py.

**Fala:**

Este trecho mostra uma escolha simples da lógica do computador. Primeiro, criamos uma lista com todas as vinte e cinco coordenadas do tabuleiro. Os dois laços da compreensão de listas combinam cada linha com cada coluna. Depois, random.shuffle embaralha a ordem dessas coordenadas. A cada rodada, pop retira uma posição da lista e devolve seus valores. Como a posição sai da lista, ela não pode ser escolhida novamente. O computador não consulta a localização dos navios para decidir onde atacar. Além de evitar repetições, essa solução facilita salvar a partida: basta guardar as coordenadas restantes na ordem atual. É um exemplo de como uma estrutura de dados pode simplificar uma regra do jogo.

## Slide 9 — Validação e testes

**Henrique — 08:00 a 09:05 (65 s)**

**Ação:** Mostre os resultados resumidos. Não execute a suíte durante a fala, a menos que o professor solicite. Não afirme que testes eliminam toda possibilidade de erro.

**Fala:**

A versão apresentada passou por quatorze testes automáticos. Um desses testes simula cem partidas completas e verifica os dois resultados possíveis: vitória e derrota. Outros conferem entradas inválidas, tiros repetidos, ocultação dos navios e cálculo da pontuação. Também há testes de arquivos, incluindo salvar e carregar, conteúdo corrompido e falha de gravação. Um teste integrado percorre o menu, salva uma partida, volta ao menu, carrega, vence e consulta o ranking. Um ponto de atenção foi manter o estado coerente ao recuperar um save. Por isso, a validação confere o tamanho dos tabuleiros, os contadores e os tiros disponíveis. Esses testes ajudam a encontrar falhas, mas o ensaio da demonstração continua importante para conferir o uso real.

## Slide 10 — O que o projeto demonstra

**Fábio — 09:05 a 10:00 (55 s)**

**Ação:** Encerre perto de 10:00 e deixe o slide visível para perguntas. As perguntas do professor ficam fora dos dez minutos planejados.

**Fala:**

O Náufrago reúne os conteúdos da disciplina em um jogo completo de terminal. As condicionais definem as decisões, os laços controlam as rodadas, as funções separam as operações e as estruturas de dados representam a partida. Os arquivos permitem retomar o progresso e manter um ranking entre execuções. O GDD registra as regras e acompanha a organização do código. Como melhorias futuras, podemos permitir o posicionamento manual da frota, acrescentar níveis de dificuldade e criar um modo para duas pessoas no mesmo computador. Esses recursos são propostas, não fazem parte da versão atual. Encerramos a apresentação do Náufrago. Obrigado pela atenção. Eu e o Henrique estamos à disposição para as perguntas.

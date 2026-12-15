# Diário de Bordo

## Dia 1 (03/09/26)
- O que fiz: criei a estrutura inicial do repositório, criei o começo da estrutura do projeto e realizei os primeiros commits.
- Onde travei: Travei na criação do repositorio no github, e na criação das pastas.
- O que entendi hoje: como criar um repostório, colocar um venv, mecher com mais facilidade com o terminal, transformar um repositório em uma pasta, aprendi a fazer um commit para o github

## Dia 2 (04/09/26)
- O que fiz: aprendi o .gitignore linha por linha (expliquei cada uma em voz alta), decidi a estrutura dos heróis (dicionário dentro de lista, com justificativa), escrevi cadastrar_heroi junto com a IA e listar_herois sozinho — meu primeiro for.
- Onde travei: em dois NameError — um porque o arquivo não estava salvo, outro porque a linha herois = [] tinha sumido. No fim do dia descobri que o baú está no lugar errado (dentro da função) e o print da listar mostra o dicionário cru; o sono bateu e deixei a correção para amanhã.
- O que entendi hoje: ler traceback de trás para a frente, a diferença entre editor e disco (salvar!), escopo (o que nasce dentro da função morre com ela) e como o for percorre uma lista.

## Dia 3 (07/09/26)
- O que fiz: corrigi sozinho os dois bugs deixados do Dia 2 — movi o baú (`herois = []`) para o escopo global e formatei o print da listar com a f-string (três buracos, cada campo com o `heroi` na frente). Commitei as duas correções.
- Onde travei: tentei chamar a função no mundo do `>>>` e deu NameError (typo: cadastar sem o r, e o REPL não conhecia meu arquivo); no print, imprimi o baú inteiro e depois pus a vírgula dentro das chaves, o que criou uma tupla — a saída saiu toda entre parênteses.
- O que entendi hoje: a diferença entre `python` (REPL, mundo em branco) e `python -i codice.py` (roda o arquivo e deixa as funções vivas); cada `{...}` da f-string guarda uma única expressão e a vírgula de texto fica fora; `heroi` é um dicionário, não uma biblioteca; e o `git add -p` deixa escolher trecho por trecho no commit.

## Dia 4 (08/09/26)
- O que fiz: escolhi a busca por nome como próxima função e a escrevi do zero em três tentativas — o `return` cortava o laço no primeiro giro (devolvia sempre o primeiro herói), o mesmo nome em duas caixas engolia o procurado, e a variável do `for` tinha que ser um nome simples. No fim digitei a versão certa: ela encontra Gandalf e fica em silêncio quando o nome não existe.
- Onde travei: na comparação — `if nome == str` nunca disparava, e `for heroi["nome"] in herois` dava NameError, porque a variável do `for` é uma caixa nova que o próprio loop cria, com nome simples; o `["nome"]` pertence à comparação, não ao `for`.
- O que entendi hoje: ler o TypeError de argumento faltando (a chamada precisa passar o que a função exige), que `str` é um tipo e não um valor, e que o `for` cria a caixa a cada giro — por isso a variável dele tem nome simples.

## Dia 5 (09/09/26)
- O que fiz: paguei a dívida da Regra 4 (expliquei a buscar_heroi em voz alta), aprovei o diário do Dia 4 e escrevi a filtrar_herois_por_classe — lista aprovados nascendo dentro da função, append do herói inteiro e return depois do loop. Commitei.
- Onde travei: chamei a função sem segurar o resultado — a caixa `magos` nunca tinha sido criada e o `print(magos)` deu NameError; a minha versão do meio dizia "é um mago" até para os Rangers (texto fixo dentro de função genérica mente); e filtrei "Magos" com s e recebi lista vazia — a comparação é letra por letra, e a lista vazia é a resposta honesta.
- O que entendi hoje: uma função sem return entrega None — o valor evapora; segurar o resultado é trabalho do `=` (mãos, não olhos); o return é o que deixa o chamador usar o resultado depois; e reconheci que o filtro é o mesmo esqueleto da busca — percorre, filtra, entrega.

## Dia 6 (12/09/26)
- O que fiz: fechei o rastro do Dia 5 (adendo no IA.md sobre o CLAUDE.md) e escrevi a mostrar_numeros — o total com len, o cofre acumulador para a média, e a caixa do campeão (duas caixas reescritas juntas pelo if, nível e nome).
- Onde travei: a buscar_heroi "não voltava nada" — o baú estava vazio (cada sessão nasce com baú novo; o programa não tem memória, e é de propósito); depois o "Gandalf " com espaço invisível no fim não era encontrado (o len provou: 8 letras, não 7); e o REPL insistia na função velha — editar o arquivo não alcança o Python que já está rodando.
- O que entendi hoje: as três camadas onde o código vive (editor, disco, processo), a sonda len para medir strings, e o coração do acumulador — caixa = caixa + x usa o valor velho para fabricar o novo; na caixa do campeão, a reescrita só acontece quando o if deixa entrar.

## Dia 7 (13/09/26)
- O que fiz: escrevi o menu — a porta giratória do while, o roteador de if/elif, as caixas nome e classe alimentando os parâmetros da busca e do filtro, o aprovados pegando a bola do return, e a chave de ignição menu() no fim do arquivo. O programa agora roda sozinho com python codice.py. Com isso, as seis funções estão completas.
- Onde travei: na condição do while (escrevi == no lugar de != — a porta girava ao contrário); na releitura da pergunta (deixei o "s ou n" fora do loop, inalcançável — e ainda inventei a recursão sem querer, menu() chamando menu()); e no filtrar, que devolvia a lista e o menu não pegava — silêncio total (num programa, ninguém mostra nada de graça, só o REPL mostra).
- O que entendi hoje: o contrato do while — roda ENQUANTO a condição for verdadeira e para quando vira falsa, e a pergunta refeita no fim do corpo alimenta a próxima verificação; que funções se chamam (o menu é o capitão); e que usabilidade é pensar em quem usa o programa, não em quem escreve.

## Dia 8 (14/09/26)
- O que fiz: escrevi o README sozinho, em três versões — título, o que é (com a honestidade do Ato I: os dados somem quando o programa fecha), as seis funções e a seção Como rodar com o bloco de código. Commitei.
- Onde travei: quase nada — o texto fluiu; o único tropeço foi deixar o documento só no editor (a lição das três camadas: o disco ficou vazio até o Ctrl+S) e escrever "o comando, em um bloco de código" como texto, antes de aprender que o bloco é formatação do markdown, três crases.
- O que entendi hoje: que o README é a vitrine e responde três perguntas — o que é, como rodar, o que funciona — garantindo o critério de rodar em outra máquina; que markdown usa ``` para blocos de código; e que justificativa de decisão (a língua) não precisa pedir desculpas na vitrine — ela mora no Rito.
- Adendo: descobri que meu GitHub estava 15 commits atrás — o commit local não é publicação; o push é a terceira camada do git. Rodei o push e o repositório público agora mostra o projeto inteiro.

## Dia 9 (15/09/26)
- O que fiz: enviei o link do repositório ao mestre e recebi dele o Ato II. No caminho,
  aprendi que repositório público se envia pelo link (ou pelo `git clone`) — o ZIP do
  GitHub baixa os arquivos, mas não carrega a história dos commits.
- Onde travei: em nada.
- O que entendi hoje: como apresentar os meus trabalhos para o mestre.


## Dia 10 (23/09/26)
- O que fiz: comecei o Ato II — primeiro ciclo branch + PR (o rastro pendente do Dia 9), decidi a arquitetura das quatro salas (entrada, decisões, relatórios, armazenamento), escrevi o ARQUITETURA.md e mergeei no segundo PR, e criei a nota de conceitos do dia no Obsidian com callouts, wikilinks e mermaid.
- Onde travei: na pergunta 4 da arquitetura — quem é o dono do baú? Demorei a ver que ninguém: ele circula por parâmetro e volta para o arquivo; e na hora de passar o caminho do vault (o link interno do Obsidian não é o caminho do disco — a IA achou a pasta no Explorador).
- O que entendi hoje: módulo é um arquivo com uma responsabilidade só; função pura recebe o que precisa e devolve o resultado sem mexer no mundo — efeito colateral é o contrário; branch é linha paralela e PR é a porta da frente da main; e arquitetura se desenha no papel antes de codar.

## Dia 11 (24/09/26)
- O que fiz: criei o armazenamento.py — a salvar_herois grava o baú no pergaminho herois.json em JSON, com o José saindo acentuado; decidi que o arquivo de dados fica fora do repositório e aprendi o git check-ignore. Dois PRs mergeados (o módulo e a linha do .gitignore).
- Onde travei: na explicação da Regra 4 — o with e o json.dump eu não sabia explicar, e a IA destrinchou linha por linha até eu re-explicar com as minhas palavras; e no mistério do herois.json que continuava no git status — o commit tinha levado só o armazenamento.py (editor aberto não é linha salva).
- O que entendi hoje: JSON é serialização — traduz estrutura da memória em texto e de volta; o with é o guarda-chuva que fecha o arquivo aconteça o que acontecer; "w" é o modo gravar; encoding utf-8 + ensure_ascii False são as duas chaves anti-"JosÃ©"; e dado gerado a cada execução não entra no repo — vai para o .gitignore.

## Dia 12 (27/09/26)
- O que fiz: escrevi a carregar_herois — o espelho do salvar (modo "r", json.load, return) — e, depois de ver os dois monstros explodirem na minha frente (FileNotFoundError e JSONDecodeError), armei os dois caçadores try/except com avisos em português. O critério 4 do Ato cumprido na prática, no oitavo PR.
- Onde travei: no traceback longo do JSON rasgado — quatro andares de arquivos internos do Python; e duvidei de mim mesmo achando que o primeiro except nem existia — ele estava lá, só não era o caçador daquele monstro.
- O que entendi hoje: exceção é um erro que interrompe o programa se ninguém capturar; try/except é o caçador específico — capturar Exception esconderia bugs de verdade; no traceback longo, a regra é pular os arquivos dos outros e achar o meu; e "r" lê sem apagar, json.load reconstrói e o return entrega.

## Dia 13 (28/09/26)
- O que fiz: integrei o ciclo do dia — a ignição em três atos (carregar → menu → salvar) — e vi o programa lembrar dos heróis entre duas vidas; depois documentei os contratos do armazenamento com type hints e docstrings. Três PRs no dia.
- Onde travei: na explicação do "herois = armazenamento.carregar_herois()" — eu disse que herois era igual ao armazenamento, quando na verdade a caixa RECEBE o baú que a função devolve; e na docstring fora do endereço — ela precisa ser a primeira instrução da função, senão é carta morta.
- O que entendi hoje: o import do próprio módulo faz as salas conversarem; a ignição vive no escopo global, por isso as funções enxergam o baú; a memória guarda até os erros (o "Mafo" ficou gravado no pergaminho); e type hints + docstrings documentam o contrato da função sem mudar o comportamento.

## Dia 14 (01/10/26)
- O que fiz: planejei a divisão dos módulos — as seis funções passaram pela mesa de operação, cada uma partida em pedaços de falar e decidir, com destino e troca de roupa. Saí com o plano completo das cinco salas: cli, regras, relatorios, armazenamento e main.
- Onde travei: mandei a buscar_heroi para o armazenamento — a regra de bolso me corrigiu (arquivo → armazenamento; decisão → regras); e não lembrava o valor surpresa do Dia 5 — o None voltou com prova.
- O que entendi hoje: o append fica com quem segura o baú (a portaria), não com a função pura; o silêncio da busca vira None — resposta explícita que o is None reconhece; o relatório devolve dicionário, repetindo a justificativa do Dia 2; e o main.py é o maestro — a ignição não mora na cli.
- Adendo (2ª sessão): implementei o regras.py — as três funções puras, testadas trabalhando juntas — e mergeei no 14º PR. Na Regra 4, achei que a busca ia imprimir o "não encontrado"; a correção: o conselho devolve, a portaria fala. Entendi o pipe `|` das placas ("dicionário OU None") e vi a primeira sala do castelo de pé.

## Dia 15 (02/10/26)
- O que fiz: construí a segunda sala — relatorios.py com a mostrar_numeros devolvendo o dicionário {"quantos", "media", "mais_forte"} e a formatar_lista devolvendo as frases prontas. Decidi o guarda do baú vazio (opção A) e mergeei no 16º PR.
- Onde travei: repeti o fantasma do dia anterior — disse que a função "ia printar o dicionário vazio"; a correção definitiva: sala que conta só devolve — o print do teste era meu, no REPL.
- O que entendi hoje: o guarda da porta (if len == 0) responde a pergunta legítima da guilda vazia com a verdade (zero, zero, None); o dicionário do relatório repete a justificativa do Dia 2; e procurar print em regras ou relatorios é não achar — o critério 2 em carne viva.
- Adendo (2ª sessão): construí a portaria — cli.py com o menu recebendo o baú por parâmetro e chamando as salas, mais a linha nova que traduz o None do campeão. Deixei escapar o "None, é o mais forte" — a IA provou no teste, e a correção era o padrão is None que eu já tinha no buscar. Todos os prints do programa moram na interface; o baú chega por parâmetro porque circula. PR #18.
- Adendo (3ª sessão): construí o main.py — o maestro que carrega o baú, passa o menu e salva no fim, com a ignição guardada pelo `if __name__ == "__main__"`. Na conferência, a sonda do `git status` ("ahead 1 commit") revelou dois furos: a correção da chave tinha ido DIRETO para a main (e nem publicada) e o armazenamento ainda imprimia os avisos. Resgatei o commit com `git branch <nome> <commit>` + `git reset --hard origin/main` e a correção entrou por PR #22.
- Onde travei: tratei a main como mesa de trabalho, e a main é a porta da frente — nem correção urgente entra sem PR. E no Furo 2, os prints do armazenamento esbarravam em dois critérios ao mesmo tempo (nenhum print fora da interface × avisar em português).
- O que entendi hoje: a tupla agora é de propósito — a vírgula no return faz dois valores viajarem juntos — e o desempacotamento (`herois, aviso = ...`) distribui nas caixas da esquerda; a sala que lembra não fala, devolve `(baú, aviso)` e a portaria lê o recado; e uma branch pode nascer apontando para um commit que já existe.
- Adendo (4ª sessão, 07/10): não escrevi código — fui conferir o projeto contra a fonte primária, o documento do programa (a Jornada do Escriba). O link do artifact não abre para a IA (o conteúdo vive atrás do meu login), então baixei o HTML e ela leu o arquivo do disco. A comparação derrubou três coisas que a gente já dava como certas: o argparse é requisito do Ato II (não é passo opcional), o PR com correções pedidas pelo mestre é critério separado da Sabotagem I, e o README não é critério de aceite do ato. Com o documento na mão, reescrevi o relatório do mestre e enviei.
- Onde travei: no código, em nada. O erro da sessão foi da nossa lista de pendências — montada de memória, minha e da IA — e quem corrigiu foi o papel.
- O que entendi hoje: que critério de aceite é lista fechada e a fonte primária vence a lembrança; que ainda falta código de verdade no ato (o argparse, e os conceitos de `finally`, `raise` e `requirements.txt`); e que o único critério que só eu posso destravar é pedir a revisão do mestre num PR.

## Dia 16 (07/10/26)
- O que fiz: aprendi o argparse do zero — as quatro peças na ordem certa (a classe, o add_argument,
  o parse_args, a caixa args) e provei o Namespace rodando os três casos no terminal (--nome Aldric,
  sem nada, e --help). Não escrevi código de produção: hoje foi dia de aprender a peça nova.
- Onde travei: no teste de memória. Fechei o arquivo e tentei reescrever as cinco linhas sem olhar: acertei o `import` e não lembrei as letras específicas do resto (`ArgumentParser`, `add_argument`, `parse_args`). O teste mediu com precisão o que o painel do Obsidian já marcava como risco (o critério Modificar) — eu entendo o conceito e não retenho a peça. E descobri um padrão meu que se repetiu três vezes na conversa: eu respondia sobre o programa em vez de responder sobre a linha.
- O que entendi hoje: que o ponto em `parser.parse_args()` é a mesma regra do `herois.append()` do Ato I — o ponto diz de quem é a ação, por isso o `parse_args` mora no objeto e não no módulo (o Python provou com o erro: `module 'argparse' has no attribute 'parse_args'`); que o `input()` espera e o `parse_args()` busca, porque os dados já chegaram na linha de comando; e que o meu gap é de detalhe, não de conceito — o que muda o treino de amanhã.

## Dia 17 (13/10/26)
- O que fiz: comecei pelo teste de memória do argparse — seis dias depois, escrevi as cinco linhas de
  cabeça e rodou de primeira (`Namespace(nome='Aldric')`), inclusive a versão melhor do print. Depois
  aprendi os subcomandos (as três peças novas) e provei os quatro casos, incluindo um comando
  recusando a opção que não é dele. No fim do dia a IA escreveu o código completo do argparse no
  main.py e o refactor da cli.py — porque eu fiquei sem tempo.
- Onde travei: na montagem dos subcomandos (precisei que a IA soletrasse as peças), e no relógio — o
  dia acabou antes de eu fazer o refactor do cli com as minhas mãos.
- O que entendi hoje: que o ponto não é "sempre parser" mas "o dono da ação" (é por isso que o
  add_parser mora no balcão e o add_argument do --nome mora no buscar); que cada comando tem as
  opções dele e o argparse recusa o resto; e que o menu e os comandos são duas portas para a mesma
  casa — é por isso que as funções da cli recebem por parâmetro em vez de perguntarem.
- Adendo (dívida aberta): o main.py e o cli.py novos estão no disco mas NÃO foram commitados —
  combinado com a IA: nada entra em commit até eu explicar cada função em voz alta e refazer os
  pedaços novos de memória (Regra 4). É a primeira coisa da próxima sessão.

## Dia 18 (15/10/26)
- O que fiz: comecei pela prova da mão — reescrevi de memória as peças novas dos subcomandos e rodei
  os quatro casos, incluindo o `--nome` obrigatório. Consertei dois erros meus lendo o traceback (um
  `TypeError` e um `SyntaxError`). Depois paguei a Regra 4 nas oito funções novas do `main.py` e do
  `cli.py` — com a IA devolvendo pergunta em vez de resposta — e no fim os dois commits entraram: o
  `cli.py` (extrair as funções de exibição) e o `main.py` (o argparse com os subcomandos). Pedi
  também uma nota de estudo completa do argparse no Obsidian, porque pelo chat eu não consigo revisar
  com calma.
- Onde travei: nas três perguntas do conceito. Eu não sabia dizer o que o `dest` faz, por que cada
  subparser só tem as suas opções, nem por que a `montar_parser` não lê a linha de comando — precisei
  que a IA desenhasse o modelo dos três objetos, que nunca tinha sido mostrado. E errei a
  `exibir_numeros` (disse que ela mostra o nível de cada membro) e repeti o padrão do Dia 16:
  responder sobre a função pelo nome dela em vez de ler a linha.
- O que entendi hoje: o modelo dos subcomandos — o balcão, o parser de cada comando e a gaveta
  `comando`; que é o `dest` que dá nome a essa gaveta (sem ele a caixa volta vazia); e que cada
  subparser tem só as opções que ele mesmo declarou, porque **declarar não é chamar**. Entendi também
  que montar a fôrma e ler a linha de comando são dois empregos separados, porque o `parse_args` lê a
  linha de comando do programa que está rodando. E as duas famílias de erro: `SyntaxError` nem chega
  a rodar, `TypeError` quebra no meio da execução.
- Adendo (dívida paga): o `main.py` e o `cli.py` entraram em commit hoje, depois da Regra 4 — a
  dívida registrada no fim do Dia 17 está encerrada.
- Adendo (faxina, vitrine e o `gh` — fim do dia): autorizei a IA a apagar as 58 branches que já
  estavam dentro da `main`, a tirar o "level:" em inglês das mensagens ao usuário e a atualizar o
  `README.md` e o `CLAUDE.md`, que ainda contavam o Ato I. Instalei o GitHub CLI (`gh`) e criei os
  dois PRs (#32 e #33) pelo terminal, eu mesmo digitando os comandos.
- Onde travei (no fim do dia): no `PATH`. Instalei o `gh` e o comando não era reconhecido, porque o
  terminal lê a lista de pastas onde procura programas quando ele **nasce** — e o terminal de dentro
  do VS Code herda a lista do VS Code, que estava aberto antes da instalação. A IA também me deu um
  diagnóstico errado nessa hora ("a pasta não está no PATH"): ela tinha escondido a mensagem de erro
  do comando. Ela mesma achou o erro e me mostrou.
- O que entendi (o `gh`): o que ele faz que o `git` não faz. Criar PR, pedir revisão e mergear PR
  **não existem no Git** — são coisas da API do GitHub, que é o site. O `git` guarda os commits; o
  `gh` conversa com o GitHub. E aprendi que o botão verde do PR não aparecer dependia de uma checagem
  que o GitHub faz depois que a página abre, não de a branch estar errada.
- Fim do Ato II: falei com o mestre e ele autorizou o início do Ato III.
- Adendo (a resposta do mestre): ele disse que estava tudo certo e que eu podia seguir. Ele não
  pediu correção nenhuma no PR — e é aí que eu tive que decidir uma coisa que ninguém tinha me
  avisado: **aprovação não é o mesmo que correção pedida**, e o critério do Ato II fala em "um PR
  com correções pedidas pelo mestre". A IA me disse isso antes de fazer qualquer outra coisa e
  não decidiu por mim. Eu escolhi não inventar correção para fechar critério: registro o que
  aconteceu de verdade — houve revisão de fora e ela aprovou — e mando uma linha para o mestre
  dizendo que, se ele tiver qualquer ajuste, mesmo pequeno, que me peça no PR.
- Adendo (o merge e as branches): pedi que a IA fizesse o merge dos dois PRs e ela fez com **merge
  commit**, que é a convenção dos 31 anteriores (não squash). As duas branches foram apagadas, aqui
  e no GitHub, e a `main` voltou a ser a única.
- O que entendi (o silêncio do comando): ao mergear, o `gh` não imprimiu **nada**. Silêncio não é
  sucesso nem falha — quem responde é a fonte. A IA conferiu no GitHub em vez de comemorar o
  silêncio: os dois PRs estavam `MERGED` (19:18:54 e 19:18:58) e a `main` já tinha andado. Ainda
  apareceu de novo o `PATH` do dia: o `gh` não era encontrado no terminal dela, e ela teve que
  chamar o programa pelo caminho completo.
- Achado no fim do dia (o silêncio do `listar`) — **com o crédito corrigido no Dia 19**: a primeira
  versão deste parágrafo dizia "rodei o programa e achei o buraco", mas quem rodou e quem achou foi
  a IA; eu li a prova e decidi o que fazer com o achado. O que aconteceu de fato: a IA foi rodar o
  programa só para conferir que os merges não tinham quebrado nada — e o `python main.py listar` não
  imprimiu **nada**. Não era erro: a minha guilda está vazia (`herois.json` com `[]`) e a
  `exibir_lista` só percorre as linhas prontas; com zero heróis, o laço não roda nenhuma vez e não
  sobra mensagem. Chamando as funções direto, sem tocar no meu dado, ela provou que o `filtrar`
  também fica mudo quando nenhum herói é da classe pedida. Já o `buscar` ("Herói não encontrado.")
  e o `números` ("Nenhum herói na guilda.") avisam — então são **duas funções que falam e duas que
  ficam mudas na mesma situação**. A decisão foi minha: deixar para o Dia 19 e escrever o conserto
  sozinho. Onde arrumar eu já sei dizer, pelo que aprendi no Ato II: a frase é da portaria
  (`cli.py`), não do relatório, porque **a regra devolve dados, não frases**.

## Dia 19 (17/10/26)
- O que fiz: comecei corrigindo o rastro do dia anterior — o parágrafo do achado do `listar` estava
  na minha voz, e quem tinha achado foi a IA; ela me avisou e eu aprovei a correção. Depois escrevi
  **eu mesmo** o conserto: uma cláusula de guarda no topo do `exibir_lista` e do `exibir_filtro`, com
  a frase e o `return`. Seis linhas, nenhuma removida, `relatorios.py` intocado. Rodei os cinco
  casos e todos passaram.
- Onde travei: no `return`. Eu expliquei que ele "retém uma informação que vai poder ser usada
  depois", e não é isso: sozinho, o `return` **encerra a função na hora**. A IA mostrou uma prova (um
  `return` no meio de uma função com dois `print` — só o primeiro saía na tela) e eu reformulei
  certo. Também errei a palavra na outra resposta: disse que "a portaria resolve", e quem resolve é a
  regra — a portaria **fala**. E, antes disso, eu tinha dito que era "uma área do Python que eu ainda
  não sabia", quando o utensílio (`if len(herois) == 0`) estava no meu próprio `relatorios.py` desde
  o Dia 6.
- O que entendi hoje: a **cláusula de guarda** (*early return*) — tratar o caso esquisito no topo e
  sair, deixando o caminho principal reto, em vez de enfiar o resto dentro de um `else`. Que o
  `return` tem dois empregos: **devolver um valor** (como o `return linhas` do `relatorios.py`) e
  **encerrar a função**. E que no `filtrar` o `len()` tem que contar `aprovados`, não `herois` —
  contar o baú inteiro diria "nenhum herói na guilda" para quem tem dez.
- Adendo (os PRs): o **#36** (correção do crédito no rastro) e o **#37** (o conserto do `cli.py`)
  foram mergeados em 19/10, com as duas branches apagadas — a `main` voltou a ser a única.


## Dia 20 (19/10/26)

- O que fiz: comecei o Ato III pela **baseline** — congelar o que o programa responde hoje para poder
  provar no fim do ato que "mesmos comandos, mesmas respostas" continua valendo. A IA escreveu o
  `baseline.py` a meu pedido; o método foi proposto por ela e eu aprovei (dados fixos dentro do
  script, guardar também o código de saída de cada comando, devolver o meu `herois.json` ao que era
  num `finally`). Ela rodou duas vezes seguidas e o `baseline.txt` saiu **idêntico** nas duas, com o
  `herois.json` de volta em `[]`. Ficaram 17 comandos congelados, em dois cenários: guilda com
  heróis e guilda vazia. Commit `552c6e7`, PR **#39** mergeado por mim em 19/10, branch apagada.
- Onde travei: no `finally` — eu disse "não faço ideia" quando ela perguntou o que aconteceria se o
  bloco sumisse — e no código de saída: eu achei que o **2** do `--nivel abc` tinha a ver com os
  dados sendo comparados, e não tem. Também embolei a explicação dizendo que o 2 servia "para não
  confundir com a convenção", quando o 2 **é** a convenção.
- O que entendi hoje: o `finally` roda **mesmo quando há erro** — a prova foi um `raise` no meio do
  `try` e a mensagem do `finally` saindo antes do traceback; é a rede embaixo do trapézio, e é por
  isso que o meu `herois.json` não fica com os heróis de teste dentro. Que todo programa devolve um
  **código de saída** ao sistema (0 = deu certo, diferente de zero = deu errado; 1 é o erro genérico
  do Python, 2 é a convenção do `argparse` para comando malformado). E que nesse caso o `cadastrar`
  **nunca rodou**: o `argparse` recusou antes, e o herói não foi gravado.
- Achado do dia, registrado e não corrigido: com a guilda vazia, o `numeros` imprime "0 heróis na
  guilda", "0, é a média do nível da guilda" e "Nenhum herói na guilda." — a média 0 é esquisita, mas
  é o comportamento de hoje e a Forja não pode mudar respostas. Fica para um PR próprio, se for
  para consertar.

## Dia 21 (27/10/26)
- O que fiz: comecei a Forja pela pergunta do desenho — "o que o `Heroi` precisa saber fazer
  sozinho?". Antes de responder, procurei **onde o programa abre a gaveta de um herói**, com
  `Select-String -Path *.py -Pattern '\["'`. A primeira busca veio cheia de ruído (as listas de
  comandos do `baseline.py`) e **incompleta** (só achava aspas duplas, e o `relatorios.py` usa
  simples). Corrigi o padrão para `heroi\[` e olhando só as duas salas de dados, e achei 9 acessos
  em 7 linhas, com 3 chaves: `nome`, `classe`, `nivel`.
- Onde travei: no cansaço. Cheguei ao fim do dia sem cabeça para responder de quem é cada gaveta, e
  pedi que a IA fizesse o esboço do desenho para eu repassar amanhã. Não escrevi código hoje — de
  propósito, porque código que eu não consigo explicar não entra em commit.
- O que entendi hoje: que a busca só encontra o que o padrão descreve (a primeira pergunta era mais
  estreita que a realidade, e o resultado mentiu por omissão); e que os nove acessos são **todos
  leitura** — nenhuma das três chaves tem comportamento, o que já diz que o `Heroi` nasce com dados
  e ganha método só onde existe uma regra.
- Adendo: o esboço está em `ESBOCO-DA-FORJA.md`, numa branch, **não mergeado**. O repasse é o Dia 22:
  as cinco perguntas marcadas lá são minhas de responder antes de qualquer classe existir.

## Dia 22 (29/10/26)
- O que fiz: o repasse do esboço, e desta vez com a cabeça no lugar. Respondi as cinco decisões uma por
  uma, discordei de uma recomendação da IA (quis a `Guilda` fabricando o próprio repositório) e mudei de
  ideia depois de ver a prova — o `guilda.py` teria que nomear `RepositorioJson`, e o critério do ato
  proíbe. As cinco viraram o `DECISOES.md`, na forma "decidi X, porque Y, descartei Z". Depois escrevi
  **eu mesmo**, digitando, a classe `Heroi` no `heroi.py`: atributos públicos, `atende_por` e
  `e_da_classe`, e a lista de missões com o padrão `None`. Rodei o teste e depois o `baseline.py`:
  `git diff baseline.txt` vazio.
- Onde travei: primeiro no **começo** — abri o arquivo e pedi "o que eu escrevo aqui?", porque a página
  em branco assusta. Depois no `self`: eu expliquei que ele "é como uma gaveta que guarda as informações
  depois do fim da função", e isso é a descrição do **atributo**, não do `self`. O `self` é o **dono** da
  gaveta — este objeto aqui. E errei a causa do `NameError`: eu disse que era o `return` que prendia o
  nome dentro da função, e a causa é outra — o `nome` sozinho é procurado como variável local e global,
  e não existe em nenhum dos dois lugares; quem sobrevive é o atributo `self.nome`.
- O que entendi hoje: a diferença entre **classe** (o molde) e **objeto** (o que sai do molde); que
  `self` quer dizer "eu, este objeto"; que atributo vive no objeto e variável local morre no fim da
  função; o **argumento padrão mutável** (`missoes=[]` no cabeçalho é criado uma vez só e todos os
  heróis dividiriam a mesma lista); e que `is None` pergunta "ninguém passou nada?", enquanto `not
  missoes` também seria verdadeiro para uma lista vazia.
- Adendo: a `Missao` ficou para o Dia 23, sem arquivo criado. O commit do dia é o `2421dac`, na branch
  `esboco-da-forja` (o PR #41 ainda está aberto e **não** deve ser mergeado antes de a Forja terminar).

## Dia 23 (31/10/26)
- O que fiz: as três peças do desenho que faltavam. Primeiro o `missao.py` (`nome` e `dificuldade`), que
  eu digitei; depois o `repositorio.py`, com o contrato `Repositorio` (uma **ABC** com dois
  `@abstractmethod`) e o `RepositorioJson`, incluindo as duas conversões objeto ↔ dicionário; por fim a
  `Guilda`, que recebe o repositório **de fora** e grava a cada mudança (a Decisão 4). Escrevi sozinho o
  `buscar` e o `listar`; o `filtrar` ficou por último e, quando me perdi na linha, a IA fechou. Três
  commits — `558a7a4`, `e085c30`, `777c387` — na branch `esboco-da-forja`. Rodei o `baseline.py` depois
  de cada um: `git diff baseline.txt` vazio nas três vezes.
- Onde travei: (1) no `missao.py` escrevi o corpo fora da indentação e tomei um `IndentationError` — foi
  a primeira vez que li o traceback **de trás para frente** e funcionou; (2) colei texto no lugar errado
  do `repositorio.py`, sem selecionar o que ia substituir, e o arquivo ficou com imports duplicados,
  `import json` indentado **dentro** da classe e métodos órfãos; a IA reescreveu o arquivo limpo; (3) na
  conversão de volta errei três coisas de uma vez no `_para_heroi`: usei `heroi.missoes` num lugar onde
  o que chegava era um dicionário, chamei `missao.nome` num dicionário puro e devolvi dicionário onde
  precisava sair `Heroi`; (4) no fim do dia perdi a linha do que estava fazendo e parei antes do
  `filtrar`.
- O que entendi hoje: o que é uma **ABC** e por que o contrato não pode ser instanciado; que
  `@abstractmethod` é um **decorator** (um embrulho na função, escrito com `@`); que `dicionario.get("missoes", [])`
  devolve `[]` quando a chave falta, enquanto `["missoes"]` estoura `KeyError` — e que essa escolha é
  minha, é um **silêncio decidido** (herói antigo, de antes da `Missao` existir) e não um silêncio por
  descuido; que o JSON só conhece dicionário, lista, texto, número e nada — por isso a ida e a volta
  passam por um dicionário, e que `h.__dict__` **não** serve para gravar, porque mostra
  `<missao.Missao object at 0x...>`; que o repositório é a **alfândega**, o único lugar que traduz; e que
  `=` no cabeçalho é valor padrão, enquanto `:` é anotação (`nome: str`), que é documentação e não
  obrigação.
- Adendo: **a Regra 4 do Dia 23 está devendo.** Pedi que a explicação em voz alta ficasse para amanhã e
  os commits foram feitos na branch `esboco-da-forja`, que fica **sem merge** até eu explicar. Nada
  entrou na `main`; a regra não foi cumprida, foi **registrada como pendente**.

## Dia 24 (02/11/26)
- O que fiz: comecei pagando a **Regra 4 do Dia 23** — expliquei o desempacotamento
  (`herois, aviso = carregar()`, porque a função devolve uma **tupla** de dois) e por que o
  `return` dentro do `for` perde heróis (a prova mostrou `['Aldric']` em vez de `['Aldric',
  'Cedric']`). Depois **religuei o programa nas classes**: mudei o `relatorios.py` (cinco
  linhas, `heroi['nivel']` virou `heroi.nivel`), mudei os corpos de três funções do `cli.py`
  e errei os cabeçalhos, e a IA fechou o `cli.py` e o `main.py`. Apaguei o `regras.py` e
  mantive o `armazenamento.py`, com comentário, porque o `codice.py` do Ato I ainda o usa —
  foi a **Decisão 6 revisada**, depois de o `grep` mostrar que apagar os dois quebraria a
  história. Rodei a baseline: **idêntica**, 17 comandos com as mesmas respostas. Subi a
  branch (`origin` estava parado desde o Dia 22) e atualizei o PR #41 com o antes/depois.
- Onde travei: primeiro nos **cabeçalhos** do `cli.py` — troquei o corpo das três funções e
  esqueci que o parâmetro ainda se chamava `herois`, então o `NameError: name 'guilda' is not
  defined` apareceu no primeiro teste. Depois, na pergunta do **custo** da Decisão 4: eu achei
  que a resposta precisava de um Ato novo ("o programa não salva no final, precisamos do Ato
  IV"), quando a resposta estava no comportamento do próprio programa hoje.
- O que entendi hoje: o que é **desempacotamento** de tupla e por que a função pode devolver
  dois valores numa chamada só; que o `return` **encerra** a função, e por isso dentro do
  `for` ele abandona o resto da lista; que o **cabeçalho** de uma função é a lista de nomes que
  existem lá dentro; e o **custo** de trocar "grava no fim" por "grava a cada mudança" — some
  a rede de segurança, sobra uma escrita deliberada. Prova: com o `herois.json` corrompido, o
  `listar` de hoje **não** sobrescreve o arquivo; o de ontem teria escrito `[]` por cima.
- Adendo: **Regra 4 do Dia 24 também paga**, no fim da sessão, com a frase "não existe mais a
  rede de segurança em torno do código, deixa ele mais vulnerável de certa forma". O merge do
  PR #41 continua sendo decisão minha, não da IA.
- Adendo (o fechamento do ato, 02/11 à noite): fiz o **merge** do PR #41 — commit `791d47e` —
  e apaguei a branch `esboco-da-forja` local e no remoto; a `main` voltou a ser a única. Rodei
  a baseline **na `main` mergeada**: `git diff baseline.txt` vazio, os 17 comandos iguais. O
  mestre **viu, autorizou e liberou o Ato IV** — com isso o último critério do Ato III está
  cumprido. A limpeza do rastro (README, "Estado do projeto" do `CLAUDE.md`, este diário) foi
  feita pela IA numa branch própria, `fecha-o-ato-iii`, porque a regra do projeto é não
  commitar direto na `main`.
- Adendo (a consolidação, 02/11 — última sessão do dia): antes de começar o Ato IV, pedi um
  **documento único** no Obsidian com todos os conceitos que eu vi e estudei do Dia 1 ao 24, na
  forma mais completa possível. A IA escreveu o *Compêndio* — cinco camadas (linguagem, dados,
  porta de comando, objetos, ofício), 111 seções, 98 callouts, com o código real do projeto, as
  seis perguntas do Rito com resposta modelo e a tabela dos meus 31 erros.
- Onde travei: não escrevi código hoje — a sessão foi de consolidar o que já existe. O único
  atrito foi de **autoria**: o documento está bom, mas está na voz da IA; agora é minha tarefa
  reescrever com as minhas palavras as seções que não soarem como eu.
- O que entendi hoje: que **o documento só vale depois que eu o reescrevo** — material de
  estudo lido não é material de estudo; e que a IA também erra e corrige com prova: ela tinha
  escrito "a variável do `for` tem que ser um nome simples" como regra decorada, testou, e
  descobriu que o `for` **aceita** `heroi["nome"]` — o que dá `NameError` é o dicionário
  `heroi` não existir, porque o alvo do `for` **escreve**, não cria.

### Dia 25 — 04/11/2026
  - O que eu fiz: Comecei a fazer a tarefa que o mestre me pediu para fazer nesta semana, baseada na avaliação que ele fez dos Atos ja completos.
  - Onde travei: Não "travei" em nada, mas demorei um pouco para entender com ia ficar a estrutura da tabela do PREVISOES.md, mas endenti rapidamente logo depois.
  - O que eu entendi: A importancia de analisar as saídas do códgo de acordo com as diferentes circuntâncias que podem acontecer quando o programa estiver operacional.

### Dia 26 — 06/11/2026
  - o que eu fiz: Continuei com o desonvolvimento do PREVISOES.md, e consegui finaliza-lo, parei antes de ir para o DECISOES.md, que ficou para terminar amanhã.
  - Onde trabei: travei principalmente quando me deparei com os meus prórios erros nos exercícios do PREVISOES, escrevi conceitos errados e tive que corijir a maioria.
  - o que eu entendi: que eu precisava estudar mais o programa e começar a entender melhor o que cada coisa faz, para poder melhoe entender o programa como um todo.

### Dia 27 — 18/11/2026
- **Fiz**: Voltei depois de dias ao codice para dar um olhada em como estava as coisa, já que tinha compromissos com a escola e fazia um tempo que eu não pegava no codigo. Decidi em fundir os casos 3, 4 e 5, e escolher o tudo ou nada.
- **Travei**: Em nada.
- **Entendi**: que algumas coisas precisam ser reavaliadas com cuidado para não se ter furos em um programa.

### Dia 28 — 20/11/2026
- **Fiz**: Terminei o DECISOES.md, ajustando o que faltava para terminar, e decidi que caso um pergaminho não esteja completo ele nnnão entra no codigo, tudo ou nada. 
- **Travei**: Em algumas aplicações da regar 4, onde dei uma respotas erradas em relação a alguns Expects.
- **Entendi**: Que é muito importante deixar o programa o mais organizado possivel, e que é muito importante conferir tudo para ver que não tem nenhum furo.

### Dia 29 — 23/11/2026
- **Fiz**: Corrigi o T1 e fiz o T4, o que já me fez avançar bastante hoje.
- **Travei**: Travei no T4 no hora de reescrever as funções e tive que conseultar a função que estva tentano reescrever pois não estava conseguindo lembrar.
- **Entendi**: Que eu preciso ter mais domínio da linguagem e da lógica, para não precisar ficar decorrando mas, sim entender o código.

### Dia 30 — 25/11/2026
- **Fiz**: Descobri que havia duas entradas que quebravam, por conta dos valores, uma letra no lugar do nível.
- **Travei**: Travei, problema do README em outra máquina, onde descobri um problema. 
- **Entendi**: Que os detalhes são de uma importância crucial no programa.

### Dia 31 — 27/11/2026
- **Fiz**: O T6, o mapa no papel, sem abrir o código.
- **Travei**: Travei completamento no T6 na hora de desenhar o mapa, consegui fazer um esboço intendível, mas faltava profundidade.
- **Entendi**: Que eu preciso ter um conhecimento profundo e detalhista de cada programa que vou fazer no futuro.

### Dia 32 — 07/12/2026
- **Fiz**: Terminei o T4 e a atividade de correção do Ato III que o mestre pediu.
- **Travei**: Pedi ajuda no T4 mas eu mesmo escrevi as linhas, só errei nos detalhes do código.
- **Entendi**: Que eu tenho compreesão do todo do código de como ele funciona, mas preciso aprender mais sobre os detalhes.

### Dia 33 — 09/12/2026
- **Fiz**: Provei que tive sucesso no ato III, com a troca de repositório é de duas linhas, e modelei o banco de dados.
- **Travei**: Pensei em uma forma de organização do banco de dados, mas não era a correta, a régua tinha pedido outra coisa.
- **Entendi**: que a mesma missão feita por dois heróis vira uma linha e dois pares — e que o JSON não conseguia representar isso, por isso que a troca para o sql vai ser muito importante para o resto do programa.

### Dia 34 — 14/12/2026
- **Fiz**: Troquei o respositório do programa, e isso deixou o programa da mesma forma, o comportamento do programa ficou igual.
- **Travei**: a baseline quebrou quando o banco entrou no lugar do arquivo; as 96 linhas mudaram e não era bug. Isso foi corrigido para não ter o mesmo problema que o T2
- **Entendi**: a validação estava no lugar errado — morava no repositório de JSON e o banco não sabia dela. Por isso precisou ser mudado.
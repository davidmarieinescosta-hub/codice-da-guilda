# Registro de uso de IA

## Dia 1
- Pergunta: "como criar a estrutura do ato 1"
- Resposta: recebi os comandos de terminal para criar os arquivos e o conteúdo mínimo de .gitignore/README/DIARIO/IA
- O que mudei/decidi: por enquanto nada, já que tudo que eu fiz até agora foi aprender.

## Dia 1 (2ª sessão)
- Pergunta: "analise o CLAUDE.md" — e depois enviei as seis regras da Guilda para a IA ter consciência delas.
- Resposta: a IA reescreveu o CLAUDE.md para o Ato I (antes ele descrevia um projeto Django antigo), mantendo o contrato de mentoria e adicionando as seis regras. Também adicionou .claude/settings.json ao .gitignore, porque esse arquivo guarda uma credencial de API e o repositório é público.

- O que mudei/decidi: aceitei o que a IA propôs e entendi o motivo , já que o segrdo não pode ir para um repositório público.

## Dia 2
- Pergunta: usei a IA ao longo do dia para revisar o .gitignore, decidir como representar os heróis e depurar os erros do codice.py (dois NameError).
- Resposta: a IA guiou o teste do .gitignore (eu expliquei as linhas, ela completou as lacunas), me deixou decidir sozinho a estrutura dos heróis e, nos erros, me ensinou a ler o traceback de trás para a frente e a investigar com sondas (dir(), type, a bolinha do VSCode) em vez de entregar a resposta pronta.
- O que mudei/decidi: escolhi dicionário para cada herói porque o acesso é pelo nome do campo (descartando a lista, que exigiria lembrar posições) e uma lista como baú dos heróis. Parei antes de corrigir o baú mal posicionado — fica para amanhã.

## Dia 3
- Pergunta: retomei do ponto onde paramos e pedi ajuda ao longo do dia — por que `cadastar_heroi()` dava NameError, e como arrumar o print da `listar_herois`.
- Resposta: a IA explicou a diferença entre o REPL (mundo do `>>>`, em branco) e rodar o arquivo, me devolveu pistas em vez da resposta pronta (Regra 5), rodou a minha linha para mostrar a prova — a vírgula dentro das chaves criou uma tupla —, nomeou os conceitos (tupla, dicionário vs biblioteca, convenção de aspas simples dentro da f-string) e me ensinou o fechamento do dia: commit com explicação em voz alta, diário e rastro.
- O que mudei/decidi: decidi fazer um commit único com as duas correções em vez de dois (cheguei a testar o `git add -p`, mas preferi simplificar). Mantive as entradas do Dia 2 no diário como estavam, após releitura.

## Dia 4
- Pergunta: como escrever a função de busca por nome — e, no meio do caminho, perguntei se a IA me mostrava pronto ou se eu tentava mais.
- Resposta: a IA me devolveu para tentar (Regra 5) e, a cada erro meu, rodou meu código para mostrar a prova — o `return` devolvia sempre o primeiro herói, o `if` nunca disparava. Depois da minha terceira tentativa, implementou junto a versão final linha por linha, e eu digitei — não colei.
- O que mudei/decidi: eu escolhi buscar o nome porque eu acho que quando vc quer identificar alguém primeiramente, você procura o seu nome que é algo que a diferencia de todas as pessoas.

## Dia 5
- Pergunta: como fazer a função de filtrar por classe — e como exibir o resultado de forma bonita sem prender a mensagem dentro da função.
- Resposta: a IA me devolveu pistas a cada rodada e rodou meus testes para provar os erros — o None que o chamador recebe quando a função só usa print, e o "é um mago" aparecendo para os Rangers. Me ensinou que a função separa (return entrega os dados) e a exibição exibe (responsabilidade única); que a chamada entrega o valor entre aspas (o porteiro); e que segurar o resultado é trabalho do `=` (mãos, não olhos).
- O que mudei/decidi: escolhi filtrar antes dos números para fazer por etapas, construindo algo mais linear e com evolução mais organizada; e escolhi return em vez de print porque posso querer usar o resultado depois — o print mostraria e perderia. E depois de uma conversa coma IA, eu decidi não tirar o CLAUDE.md do github

## Dia 6
- Pergunta: se o "erro" da buscar_heroi era real (ela não voltava nada), como escrever a mostrar_numeros, e por que o Python não via as minhas edições.
- Resposta: a IA provou com testes que a buscar estava intacta (baú vazio = silêncio; depois achou a impressão digital do espaço invisível no "Gandalf "). Me deu as três peças dos números (len, acumulador, campeão), explicou as três camadas editor/disco/processo, e no fim do dia — eu estava exausto, depois dos meus 40 minutos de luta — me entregou a versão final da função linha por linha, e eu digitei.
- O que mudei/decidi: escolhi a opção A (substituir o filtro de nível pela mostrar_numeros de verdade). Eu decidi fazer a forma de verdade porque seria a forma correta e mais pratica.

## Dia 7
- Pergunta: como fazer o menu — se eu posso ligar funções, se vou precisar do if, e como passar os parâmetros da busca e do filtro.
- Resposta: a IA confirmou que funções se chamam (o menu é o capitão que grita as ordens), ensinou o while (a porta giratória), o elif e o !=, me avisou das armadilhas (a condição invertida, a pergunta que precisa ser refeita dentro do loop), nomeou a recursão que inventei sem querer (menu() chamando menu()), e testou o programa inteiro com uma sessão simulada — achando o return do filtrar evaporando no menu. Também corrigiu: o Ato II resolve persistência (salvar em arquivo), não o menu.
- O que mudei/decidi: escolhi "sair" escrito em vez de um número por usabilidade — quem abre o programa entende na hora, sem consultar legenda; e deixei a opção desconhecida ser ignorada sem quebrar, para polir depois.

## Dia 8
- Pergunta: como escrever o README — o que ele precisa responder, em que língua, e como colocar o comando de rodar.
- Resposta: a IA deu o tripé (o que é, como rodar, o que funciona), apontou a seção Como rodar que faltava, ensinou o bloco de código do markdown com três crases (depois que eu escrevi a instrução como texto), revisou as três versões e me lembrou do Ctrl+S quando o arquivo do disco ficou vazio.
- O que mudei/decidi: escolhi o português porque todo o programa está nessa língua (descartando o inglês, convenção do GitHub); e mantive a nota da escolha no README.
- Adendo: perguntei se o repositório era mesmo público (o navegador deu 404); a IA investigou — o ls-remote provou que é público, e o branch -vv revelou 15 commits locais nunca enviados. Eu rodei o push e publiquei o projeto completo.

## Dia 9
- Pergunta: como enviar o repositório para o mestre, que me passou o e-mail dele.
- Resposta: a IA mostrou que o repositório público se envia pelo link (e pelo git clone), avisou que o ZIP do GitHub não carrega a história dos commits — e rascunhou o e-mail. Depois, quando o Ato II chegou, mapeou os 7 critérios e propôs a sequência de etapas.
- O que mudei/decidi: enviei o link do repositório ao mestre e recebi o Ato II e decidi que a primeira etapa dele seria a arquitetura.

## Dia 10
- Pergunta: como começar o Ato II — a arquitetura (quem fala, quem decide, quem lembra), o que fazer com o rastro pendente do Dia 9, e como organizar os resumos de conceitos no Obsidian.
- Resposta: a IA propôs começar pela arquitetura no papel e guiou com quatro perguntas (partir as funções mistas, o armazenamento vazio, a quarta sala, o dono do baú); ensinou o ciclo branch + PR na prática; rascunhou o ARQUITETURA.md — que eu expliquei em voz alta antes do merge; localizou o vault no disco e escreveu a nota de conceitos do dia com callouts, wikilinks e mermaid.
- O que mudei/decidi: escolhi começar pela arquitetura; decidi as quatro salas (menu na entrada, mostrar_numeros nos relatórios); entendi que o baú não tem dono — passa por todas e volta para o arquivo; e pedi que a IA salve o resumo de conceitos no meu vault no fim de cada sessão.

## Dia 11
- Pergunta: como fazer o armazenamento — o nome do arquivo, o formato, e um passo a passo explicativo do salvar.
- Resposta: a IA me deu as peças (with, json.dump, encoding), o passo a passo para eu digitar, testou o José no pergaminho provando o acento, destrinchou o with e o dump quando eu disse "não sei" na Regra 4, e investigou o mistério do herois.json teimando no git status — o commit não tinha levado a linha do .gitignore. Me ensinou o git check-ignore.
- O que mudei/decidi: escolhi o nome herois.json; primeiro decidi commitar o arquivo de dados, e depois de ouvir o argumento mudei de ideia — dado gerado a cada execução fica no .gitignore.

## Dia 12
- Pergunta: como escrever a carregar_herois (eu nunca tinha visto isso no meu curso) e por que o herois.json sumiu do VSCode e acusava erro.
- Resposta: a IA me deu o passo a passo do espelho (três trocas: modo "r", json.load, return); me fez reproduzir os dois monstros antes de me dar a arma (try/except); explicou o traceback longo — pular os arquivos dos outros e achar o meu; confirmou que o primeiro except já existia quando duvidei; e provou os três mundos num teste só.
- O que mudei/decidi: escrevi as mensagens de erro em português e escolhi o return [] como baú honesto — quando não há pergaminho (ou ele está rasgado), a guilda começa vazia e o programa segue vivo.

## Dia 13
- Pergunta: qual import é mais eficiente, em que documento escrever as linhas da integração, e conferir se o que eu fiz estava certo.
- Resposta: a IA mostrou que os dois imports têm a mesma eficiência — o eixo certo é legibilidade; guiou os três atos da ignição (carregar → menu → salvar); provou a memória com duas execuções seguidas e revelou o "Mafo" gravado no pergaminho; e corrigiu o endereço da docstring (primeira instrução da função, senão o Python a descarta).
- O que mudei/decidi: escolhi o import armazenamento pela origem explícita; matei o herois = [] da linha 1 — o carregar virou a única fonte do baú; e escrevi as docstrings com as minhas palavras.

## Dia 14
- Pergunta: se o plano no papel era exigência do projeto, qual desenho deixaria o programa mais completo, e qual organização ficaria melhor para a listagem, os números e o menu.
- Resposta: a IA esclareceu que o papel é exigência do Rito II (não dos critérios de aceite), recomendou com justificativas os desenhos — relatório prepara e cli imprime (B), dicionário para os três números, main.py como maestro — me relembrou o None com prova, e corrigiu a sala da busca (decisão vai para regras, não armazenamento).
- O que mudei/decidi: escolhi conversa agora e papel na reta final do Ato; fechei as escolhas B, dicionário e main.py; e montei o plano completo das cinco salas, começando a implementação pela regras.py.
- Adendo (2ª sessão): pedi à IA para organizar o arquivo e preencher as docstrings; ela testou as três funções — inclusive a busca que devolve None e o filtro que devolve lista vazia — e me corrigiu na explicação: a função pura não imprime, ela devolve; quem fala é a cli.

## Dia 15
- Pergunta: qual opção adotar para o baú vazio na mostrar_numeros, e preencher as docstrings do relatorios.
- Resposta: a IA recomendou a opção A (o guarda na porta), organizou o arquivo com as transformações do meu próprio código, preencheu as docstrings e me corrigiu mais uma vez: a função não imprime — devolve; o print do teste era meu, no REPL.
- O que mudei/decidi: escolhi A porque o relatório responde com a verdade da guilda vazia — zero, zero, ninguém — e descartei deixar explodir, que esconderia a resposta de uma pergunta legítima.
- Adendo (2ª sessão): pedi para testar o menu; a IA provou o "None, é o mais forte" da guilda vazia e me deu o padrão is None (irmão do buscar). Perguntei por que ela anda entregando mais código pronto — ela explicou a diferença entre transformação (pistas) e montagem (andaime) e me desafiou a reescrever o cli.py de memória na próxima sessão.
- O que mudei/decidi: aceitei o desafio da reescrita de memória — 15 minutos, sem olhar, como treino do critério Modificar do Rito.  


## Dia 15 (3ª sessão)
- Pergunta: como construir o main.py e o que fazer com os dois prints que sobraram no armazenamento.
- Resposta: a IA deu o esqueleto do maestro (carregar → menu → salvar, com o guarda `if __name__ == "__main__"`) e, nas sondas de conferência, achou dois furos: a correção da chave commitada direto na main (e sem push) e os prints fora da interface. Para o Furo 1 propôs o resgate (branch nascendo no commit que já existe + `reset --hard origin/main` + PR); para o Furo 2 propôs devolver `(baú, aviso)` em vez de imprimir. Testou os três mundos do pergaminho e o codice.py legado.
- O que mudei/decidi: resgatei o commit que tinha ido direto para a main — criei a branch nascendo nele, rebobinei a main e mandei a correção por PR — porque é necessário para respeitar as regras do Ato. E aceitei a mudança do armazenamento: ele deixa de imprimir e devolve (baú, aviso), porque é melhor para o programa em si.

## Dia 15 (4ª sessão)
- Pergunta: se a IA conseguia ler um link de artifact do Claude — e, depois que eu baixei o arquivo, o que o documento do programa (a Jornada do Escriba) dizia sobre o Ato II.
- Resposta: a IA não conseguiu ler o link (o conteúdo fica atrás do meu login; ela recebeu só a casca da página) e leu o HTML que eu baixei, extraindo o texto do arquivo. Comparando o documento com o repositório, achou três coisas que ela mesma tinha me dito errado antes: o argparse é requisito do Ato II, o PR com correções do mestre é critério separado da Sabotagem I, e o README não é critério de aceite do ato. Depois rascunhou o relatório corrigido para o mestre, que eu copiei e enviei.
- O que mudei/decidi: eu mandei o documento para a IA achando que era a melhor opção para ter certeza que estava avançando de forma correta em relação ao projeto, e com isso descobri que tinha algumas coisas faltando que precisavam ser resolvidas e reeditadas. Se eu não tivesse feito isso, o projeto ia ser entregue incompleto.

## Dia 16
- Pergunta: como se escreve argparse em Python — eu nunca tinha visto isso no curso, e no meio do caminho perguntei o que ia dentro dos parênteses vazios.
- Resposta: a IA me deu o mapa das quatro peças sem código (só os nomes e a ordem), me devolveu para tentar e, a cada erro, rodou o meu arquivo para provar — a ligação errada (chamar no módulo em vez de chamar no objeto), o `AttributeError` que prova que o `parse_args` não mora no `argparse`, e as saídas do `Namespace` nos três casos (com `--nome`, sem nada, e o `--help` que o argparse escreve sozinho). Explicou de onde vêm os valores do `parse_args` vazio (a linha de comando) e que o ponto do `parser.parse_args()` é a mesma regra do `herois.append()` do Ato I. No fim me aplicou o teste de memória do critério Modificar e, quando eu disse que não lembrava as letras, mudou o método do treino: parar de copiar olhando (isso treina o olho) e passar a tentar de memória e corrigir só o erro (isso treina a mão).
- O que mudei/decidi: eu decidi que o programa ia ser com comandos e com o menu porque assim o codice poderia ser usado e interpretado tanto para humanos e para outros programas. Também decidi apagar o `teste_argparse.py` em vez de commitá-lo, porque o repositório é o programa e o diário é a memória do aprendizado — um rascunho solto na raiz viraria lixo que eu não saberia se posso apagar daqui a três semanas, e o argparse de verdade entra no `main.py` na próxima sessão. E decidi que o meu treino passa a ser de detalhe, não de conceito: tentar de memória e corrigir só o erro, em vez de copiar o arquivo várias vezes.
- Adendo (correção de rastro): a IA, conferindo o `git log` a meu pedido, achou que o Dia 15 do diário tem **duas datas de commit diferentes** — as sessões 1 a 3 em 02/10 e a 4ª sessão em 07/10 — mas o cabeçalho do dia só mostrava uma. Ela mesma tinha me oferecido a correção errada (trocar o cabeçalho para 07/10, o que estragaria as outras três sessões) e voltou atrás antes de mexer. Eu escolhi a V1.
- O que mudei/decidi: escolhi a V1 (manter o cabeçalho em 02/10 e dar data própria ao adendo da 4ª sessão) em vez da V2 (cabeçalho "02/10 a 07/10"), porque a V1 diz exatamente quais sessões aconteceram em qual dia, e a V2 esconderia isso numa faixa. O ciclo de git desta correção (branch, commit, push, PR e merge) foi rodado pela IA, porque eu estava cansado — as decisões foram minhas.

## Dia 17
- Pergunta: como fazer os subcomandos do argparse (`add_subparsers`), e no fim do dia — já sem tempo —
  se a IA escrevia o código completo.
- Resposta: a IA me deu as três peças novas pelo papel (o balcão, o add_parser e o args.comando), sem
  o código montado, e uma dica sobre o ponto para eu escrever. Depois, quando eu pedi o código
  completo por falta de tempo, ela escreveu o `main.py` (parser + roteamento) e o refactor do
  `cli.py` (extrair as funções de exibição), MAS com uma condição: nada entra em commit até eu
  conseguir explicar cada função em voz alta e reescrever os pedaços novos de memória.
- O que mudei/decidi: A minha principal decisão de hoje, foi em relação da esolha de como eu ia decidir o lugar onde moraria o paser, e eu decidi que ele ficaria na main.py, já que ele ja é o maestro por definição.

## Dia 18
- Pergunta: de memória, as peças novas dos subcomandos (o teste do critério Modificar); depois o **modelo** do argparse — o que o `dest` faz, de quem são as opções de cada comando, e por que a `montar_parser` não lê a linha de comando; e, no fim, uma nota de estudo completa do argparse no Obsidian, porque estudar pelo chat não me deixa revisar com calma.
- Resposta: no teste de memória a IA não devolveu código — só a especificação (seis itens) — e depois leu as minhas saídas do terminal: `nome=None` provou que a opção não era obrigatória, e `Namespace(comando='listar')` provou que a gaveta `nome` só existe no comando que a declarou. Quando eu disse que não sabia responder, ela desenhou o modelo dos três objetos (o parser, o fabricante de parsers, o parser de cada comando) e rodou duas provas no Python: `add_subparsers()` sem `dest` devolve `Namespace()` vazio, e `main.montar_parser()` monta o parser inteiro **sem** linha de comando nenhuma. Na Regra 4, ela devolveu pergunta em vez de resposta a cada travada, me corrigiu duas vezes (a `exibir_numeros` e o "responder sobre a função em vez da linha") e explicou por inteiro só depois que eu disse que não sabia. No fim escreveu a nota [[Argparse]] no vault e a seção do Dia 18 no log de conceitos.
- O que mudei/decidi: pedi a nota de estudo completa porque eu **não consigo estudar pelo chat** — decidi que o meu material de revisão passa a ser uma nota de referência do vault ([[Argparse]]), com os meus erros e o que cada um provou, e não só o resumo do dia. Mantive a Regra 4 até o fim: os commits só saíram depois de eu explicar as oito funções em voz alta — inclusive a `exibir_numeros`, que eu errei e refiz. Já sem tempo, pedi que a IA rodasse o ciclo do git (commit, push e PR), como no Dia 16; a explicação e as decisões foram minhas.
- Adendo (faxina do repositório e vitrine): eu autorizei a IA a fazer quatro coisas de uma vez — (1) apagar as 29 branches locais e 30 remotas que já estavam dentro da `main`, (2) tirar a marca de rascunho da linha acima, (3) trocar "level:" por "nível:" nas três mensagens ao usuário (uma no `relatorios.py`, duas no `codice.py` do Ato I) e (4) atualizar o `README.md` e o "Estado do projeto" do `CLAUDE.md`, que ainda contavam o Ato I. Ela me avisou de duas coisas antes de eu ver o resultado: o primeiro comando dela para apagar as branches foi **barrado pela trava de segurança do Claude Code** (era um cano que escolhia as branches na hora, sem lista visível para conferir — ela repetiu depois de escrever os nomes por extenso e provar que todas estavam dentro da `main`); e o "level:" em inglês estava na tela do `listar` desde o Ato I, passando por todas as conferências anteriores. O `codice.py` ficou — é a prova do Ato I.
- Adendo (o `gh`, os dois PRs e o documento para o mestre): a pedido meu, a IA me passou o passo a passo do GitHub CLI (instalação pelo `winget`, login) e chegou a escrever os comandos dos dois PRs prontos — o texto das duas descrições ela escreveu em **arquivo UTF-8 fora do repositório**, para os acentos não passarem pelo terminal. Os PRs **#32 e #33 foram criados por mim**, digitando os comandos. Depois, também a pedido meu, ela escreveu o documento "Ato II — pedido de revisão" (que eu escolhi mandar como mensagem para o mestre) e mediu cada número dele no repositório com `git log`, `grep` e `ast`. Três coisas que ela achou e me contou nesse trecho: (1) o meu registro dizia que o "PR #22" tinha sido o resgate da `main` — ela conferiu e era invenção (o #22 é "corrige chave com espaços no relatório"), e trocou pela medição: dos 54 commits não-merge da `main`, 33 estão dentro de um PR e os 21 restantes são todos do Ato I; (2) ela testou **seis** cenários de arquivo corrompido e achou três que quebram com traceback (JSON válido que não é lista, herói sem a chave `nivel`, e `null`), o que eu não sabia; (3) o primeiro comando dela para apagar as branches foi barrado pela trava de segurança do Claude Code, e o primeiro diagnóstico dela sobre o `PATH` saiu errado porque ela tinha escondido a mensagem de erro do comando com `2>/dev/null` — ela me avisou dos dois em vez de deixar passar.
- Fim do Ato II: eu falei com o mestre e ele autorizou o início do Ato III.
- Adendo (correção de rastro do Dia 17): as duas versões do Dia 17 (a minha e o rascunho da IA) tinham ficado as duas no arquivo — e o mesmo já tinha acontecido no Dia 16, desde 07/10. A IA descobriu conferindo com `grep -n "^## Dia"`, fundiu cada par de seções sem perder fato nenhum e o conserto entrou no commit `920194c`. A causa foi **escrita concorrente**: nós dois escrevemos no mesmo arquivo sem combinar, e o git não avisa nesse caso (ele só marca conflito quando as duas escritas passam por commits diferentes).
- Adendo (a resposta do mestre e o merge — fim do Dia 18): eu contei à IA que o mestre respondeu "está tudo certo e pode seguir". Antes de fazer qualquer outra coisa, ela me avisou de uma diferença que eu não tinha visto: a resposta do mestre é **aprovação**, não é **correção pedida**, e o critério do Ato II pede um PR **com correções pedidas pelo mestre** — o que significava que a decisão de como fechar isso era minha, não dela. Com a escolha na mão, eu decidi duas coisas: (1) nada de inventar uma correção para cumprir critério — registra-se a verdade (houve revisão externa, e ela aprovou sem pedir mudança) e eu mando uma linha ao mestre dizendo que, se tiver qualquer ajuste, mesmo pequeno, que me peça no PR; (2) o merge é dela, e ela faz agora. Ela então mergeou os PRs #32 e #33 com **merge commit** (`gh pr merge --merge`, a convenção dos 31 anteriores), apagou as duas branches (local e no GitHub) e a `main` voltou a ser a única branch. Duas coisas que ela me contou desse trecho, em vez de deixar passar: o `gh` **não está no PATH** do terminal dela (o conceito do dia mordendo do lado dela) e ela chamou o programa pelo caminho completo; e o comando de merge **não imprimiu saída nenhuma** — em vez de tomar silêncio por sucesso, ela conferiu contra o GitHub e me mostrou: `#32 MERGED 19:18:54`, `#33 MERGED 19:18:58`, `main` em `f8577ac`. A escrita dos três documentos deste adendo (DIARIO, este arquivo e o "Estado do projeto" do CLAUDE.md) foi pelo ciclo de sempre: branch, commit, PR.

## Dia 19

- Correção (o crédito do achado): a entrada do Dia 18 sobre o silêncio do `listar` foi escrita pela IA **na minha voz**, dizendo que eu tinha rodado o programa e achado o buraco. Não foi isso: quem rodou e quem achou foi ela, no fim do dia, enquanto conferia se os merges não tinham quebrado nada; eu li a prova e decidi o que fazer com o achado (deixar para o Dia 19 e escrever o conserto eu mesmo). A descoberta e a redação eram da IA, e a IA me avisou disso — em vez de deixar o texto passar por meu. Corrigido no `DIARIO.md` em 17/10, antes de qualquer código do dia. Fica o registro de que o **PR #35**, que levou esse achado para o diário, foi mergeado por mim em 15/10.
- Pergunta: como fazer o `listar` e o `filtrar` avisarem quando não há o que mostrar. Eu comecei dizendo que era uma área do Python que ainda não sabia e pedi ajuda.
- Resposta: a IA não me deu o código. Primeiro perguntou qual área eu achava que era, e mostrou que o utensílio já estava no meu `relatorios.py` (o `if len(herois) == 0` do Dia 6). Explicou de onde vinha o silêncio — o `print` mora dentro do `for`, e um `for` sobre lista vazia não roda — e me deu o **formato sem o código**: a pergunta antes do laço, a frase e o `return`. Me deixou escolher entre `len(herois) == 0` e `not herois`, e recomendou a primeira porque é a que eu consigo explicar em voz alta. Quando eu disse que não tinha entendido, ela mostrou **uma** das funções inteira, explicada linha por linha, e me deixou a outra para escrever. Depois de eu escrever as duas, rodou os cinco casos e apontou dois detalhes: um espaço sobrando depois do ponto (o mesmo tipo de detalhe do Dia 18) e o texto da frase — que ela deixou como meu. Na Regra 4, eu expliquei o `return` errado e ela me corrigiu com uma prova, em vez de aceitar a resposta.
- O que mudei/decidi: escrevi as duas funções eu mesmo, **digitando, não copiando**. Decidi contar `aprovados` e não `herois` no `filtrar` — foi a decisão fina do dia e eu acertei sozinho. Mantive a minha frase e aceitei tirar o espaço sobrando. Antes do commit, expliquei em voz alta as três coisas que ela perguntou: por que `aprovados`, o que o `return` faz e por que a frase é da portaria.
- Adendo (os merges): eu autorizei os merges do **#36** e do **#37** em 19/10; a IA mergeou os dois com merge commit, apagou as branches e me mostrou a conferência no GitHub. Nesta sessão ela precisou chamar o `gh` pelo caminho completo de novo — o `PATH` do terminal dela continua sem a pasta do GitHub CLI.

## Dia 20

- Pergunta: como começar o Ato III. Eu escolhi entre a baseline (congelar o que o programa responde hoje)
  e a teoria (estudar objetos antes de tocar no código), e escolhi a baseline.
- Resposta: a IA escreveu o `baseline.py` — um script que roda todos os comandos do programa com dados
  de teste fixos e grava saída, mensagem de erro e **código de saída** de cada um num `baseline.txt`
  versionado. Ela propôs o método (dados dentro do script para a medida ser reprodutível; guardar o
  código de saída, porque o `argparse` devolve 2 e isso faz parte do contrato; devolver o meu
  `herois.json` ao que era num `finally`), rodou duas vezes para provar que o resultado é idêntico, e
  acrescentou um segundo cenário — guilda vazia — depois de ver que o primeiro só media a guilda cheia.
  Na Regra 4 ela fez duas perguntas antes do commit e, em vez de aceitar a minha primeira resposta,
  mostrou duas provas rodadas: um `raise` dentro de um `try/finally` (o `finally` imprime antes do
  traceback) e os três comandos com os códigos de saída lado a lado (`listar` 0, `--nivel abc` 2,
  `buscar` sem `--nome` 2).
- O que mudei/decidi: escolhi a baseline em vez da teoria porque o critério do ato é "mesmos comandos,
  mesmas respostas" — sem uma medida, isso vira memória, e memória não prova nada. Aprovei o método
  proposto pela IA e autorizei o merge do PR #39 depois de conseguir explicar as duas perguntas. O que
  eu **não** sabia e precisei aprender no caminho: o `finally` roda mesmo quando há erro, e o
  `cadastrar --nivel abc` não cadastra nada — o `argparse` recusa antes de o programa rodar.
- Achado que ficou registrado sem conserto: com a guilda vazia, o `numeros` imprime uma média 0 antes de
  dizer que não há heróis. É o comportamento de hoje; mudar isso agora quebraria a própria baseline.

## Dia 21

- Pergunta: onde eu rodo a busca que a IA pediu; depois, sem cabeça para continuar, pedi que ela fizesse
  o trabalho do dia e deixasse tudo para o repasse de amanhã.
- Resposta: ela mostrou como abrir o terminal integrado do VS Code e lembrou que ali o shell é o
  PowerShell, não o bash — o `grep` que ela tinha passado não existe ali, e o equivalente é
  `Select-String`. Depois de eu mandar a saída, ela apontou duas coisas que eu não tinha visto: metade
  das linhas era ruído (as listas de comando do `baseline.py`, não gavetas de herói) e a busca estava
  **incompleta**, porque o padrão só pegava aspas duplas e o `relatorios.py` usa simples. Com o padrão
  corrigido, 9 acessos em 7 linhas. Quando eu disse que estava cansado, ela recusou escrever o código
  das classes — não por falta de tempo dela, mas porque a Regra 4 proíbe commitar o que eu não consigo
  explicar — e escreveu só o esboço do desenho, com as alternativas descartadas e cinco perguntas
  abertas para eu responder amanhã.
- O que mudei/decidi: decidi **parar o dia** por cansaço em vez de seguir empurrando, e pedir o esboço
  em vez do código. O esboço fica numa branch sem merge: ele não vale nada até eu responder as cinco
  perguntas e conseguir desenhar as quatro salas sozinho.

## Dia 22

- Pergunta: as cinco decisões do esboço, uma por uma; depois "o que eu escrevo no arquivo?" e "me mostra
  e me explica o que vai nas partes em `#`"; e, no fim, o que acontece se eu esquecer o `self.`.
- Resposta: a IA não deu a resposta de nenhuma das cinco — perguntou o porquê, deu a alternativa
  descartada e, quando eu discordei da recomendação dela (fabricar o repositório dentro da `Guilda`),
  rodou uma prova com duas versões da classe mostrando que a `Guilda` que fabrica não aceita um
  repositório de mentira e precisa **nomear** `RepositorioJson`. Só então eu mudei de ideia. Na parte do
  código, ela deu primeiro o esqueleto com `# aqui:` e três conceitos explicados (`class`, `self`,
  atributo); quando eu disse que precisava estudar mais e pedi o código, ela mostrou a classe inteira
  explicada linha por linha — inclusive por que `is None` e não `not missoes`, e por que `return a == b`
  não precisa de `if/else`. Antes de eu commitar, rodou duas provas: uma classe sem o `self.` (o
  `NameError: name 'nome' is not defined`) e duas instâncias para provar que as listas de missões não
  são compartilhadas.
- O que mudei/decidi: as cinco decisões foram minhas — atributos para ler e método para comparar;
  `Missao` com `nome` e `dificuldade`, gravada sempre; herança de uma `ABC`; `Guilda` recebendo o
  repositório de fora; contas continuando no `relatorios.py`. Digitei o `heroi.py` eu mesmo, a partir do
  código que a IA explicou; a IA escreveu o `DECISOES.md` a partir das minhas decisões. Decidi também
  deixar a `Missao` para o dia seguinte, mesmo estando no meio do arquivo.

## Dia 23

- Pergunta: "onde eu coloco esse código", "olhe para ver se coloquei certo", "como eu faço para fazer
  isso" (a conversão de dicionário para `Heroi`), "me explique o que eu tenho que fazer" (os métodos da
  `Guilda`) e, no fim, "eu me perdi na situação, fui fazer outra coisa, pode finalizar pra mim?".
- Resposta: a IA explicou o `IndentationError` de trás para frente em vez de consertar o arquivo; depois
  do paste que estragou o `repositorio.py`, reescreveu o arquivo limpo e **deixou as duas conversões em
  branco**; quando eu tentei o `_para_heroi`, mostrou as três inversões que eu tinha feito (dicionário
  tratado como objeto, objeto tratado como dicionário, `dict` devolvido no lugar de `Heroi`) e só então
  escreveu a versão certa. Na `Guilda`, deu o `buscar` inteiro explicado e deixou `listar` e `filtrar`
  para mim; eu fiz os dois primeiros. **A IA escreveu o `filtrar`** quando eu disse que tinha me
  perdido, e provou que ele bate com o `regras.py` antigo. Também corrigiu a mensagem de um commit meu
  que ela mesma tinha estragado com sintaxe de PowerShell (`@'…'@`) dentro do bash. Escreveu ainda este
  rastro e a entrada do `DIARIO.md`.
- O que mudei/decidi: decidi deixar a explicação da Regra 4 para amanhã e mandar commitar assim mesmo —
  ciente de que a regra diz "nunca 'depois eu vejo'". A decisão de contornar foi minha, com o limite
  que a IA propôs e eu aceitei: os commits ficam na branch `esboco-da-forja`, **sem merge**, até eu
  explicar em voz alta. Aceitei o `.get("missoes", [])` como silêncio **decidido** para herói antigo,
  depois de ver o `KeyError` da alternativa, e escolhi o `RepositorioJson` como o único lugar que traduz.
  O nome das classes e as cinco decisões são do Dia 22 e continuam valendo.

## Dia 24

- Pergunta: "vamos começar"; depois as duas perguntas da Regra 4 do Dia 23 (por que duas
  variáveis recebem de uma chamada só e por que o `return` do `filtrar` fica fora do `for`);
  "me explique o que eu tenho que fazer" no `relatorios.py` e no `cli.py`; a decisão sobre o
  que fazer com o `regras.py` e o `armazenamento.py`; e, no fim, "vamos cumprir a regra 4".
- Resposta: a IA provou por execução em vez de discutir — mostrou que `carregar()` devolve uma
  **tupla**, rodou a versão com `return` dentro do `for` ao lado da certa (`['Aldric']` contra
  `['Aldric', 'Cedric']`), e mostrou que o aviso **não** é sobre herói antigo sem missões, e
  sim sobre o pergaminho ausente ou rasgado. No `cli.py`, ela apontou que eu tinha mudado os
  corpos mas não os cabeçalhos, provando com um `NameError`. Antes de apagar o
  `armazenamento.py`, rodou um `grep` que achou o `codice.py` usando o arquivo — e refez a
  decisão comigo. **A IA escreveu** o `exibir_numeros`, o `cadastrar_heroi`, o `menu`, o
  `main.py`, o `DECISOES.md` (decisões 6 e o custo da 4), o texto do PR e este rastro.
- O que mudei/decidi: escolhi **C** na Decisão 6 — apagar só o `regras.py` e manter o
  `armazenamento.py`, "porque ele vai seguir as regras do ato e não quebrar o programa".
  Decidi também que a IA podia commitar antes de eu responder a Regra 4 (segunda vez seguida),
  com a pendência registrada; e paguei a regra no fim da sessão, explicando que o que se perde
  é a rede de segurança. O push e a atualização do PR #41 foram autorizados por mim. **O merge
  não** — esse fica para quando eu revisar o PR.

## Dia 24 — adendo (o fechamento do ato)

- Pergunta: "fiz o merge, confira tudo" e, depois de o mestre responder, "o mestre viu e
  autorizou, liberou o ato IV, ajeite as coisas".
- Resposta: a IA conferiu o merge por três caminhos (`gh pr view 41 --json state`, `git branch
  -a` e a baseline rodada na `main`) e achou tudo certo: PR `MERGED`, commit de merge
  `791d47e`, branch apagada local e no remoto, baseline idêntica. Depois **atualizou** o
  `README.md` (que ainda listava o `regras.py` como se ele existisse), a "Visão geral" e o
  "Estado do projeto" do `CLAUDE.md`, este `IA.md` e o `DIARIO.md` — numa branch própria,
  `fecha-o-ato-iii`, porque a regra do projeto proíbe commit direto na `main`.
- O que mudei/decidi: o merge foi **meu**, executado por mim, e a autorização do mestre foi
  relatada por mim — a IA não falou com ele. Decidi limpar o rastro **antes** de abrir o Ato IV,
  para o repositório não ficar descrevendo um programa que não existe mais.



- O que aconteceu, e ficou no rastro: quando a IA foi mergear esse PR de documentação
  (#42) sozinha, o próprio sistema a **bloqueou** — "o projeto determina que o merge é
  decisão do autor". Ela me contou o bloqueio em vez de esconder, e o PR ficou esperando
  o meu merge, como o #41. A regra que sobra para as próximas sessões: **a IA nunca
  mergeia**, nem PR de documentação que ela mesma abriu.

## Dia 24 — adendo (a consolidação, e o fechamento da sessão)

- Pergunta: "eu quero um documento no obsidian explicando com o máximo de detalhes e
  explicação todos os conceitos, que eu vi e estudei até aqui com a forma mais completa
  possível de explicação e detalhes" — pedido antes de qualquer coisa do Ato IV. Depois:
  "vamos encerrar a sessão".
- Resposta: a IA escreveu o **Compêndio — todos os conceitos (Dias 1 a 24)** no vault,
  em cinco camadas (a linguagem, os dados que sobrevivem, a porta de comando, os objetos,
  o ofício), com 111 seções, 98 callouts, o código real do projeto, as seis perguntas do
  Rito com resposta modelo e a tabela dos 31 erros. **A IA errou duas vezes e corrigiu com
  prova:** (1) escreveu "a variável do `for` tem que ser um nome simples" como regra
  decorada; testou e descobriu que `for heroi["nome"] in herois` é aceito pela linguagem —
  o `NameError` vem de o dicionário `heroi` não existir, porque o alvo do `for` escreve,
  não cria a caixa; (2) tinha escrito uma frase confusa sobre o `return` dentro do `for`,
  misturando os dois casos (devolver um só × devolver todos) — separou em dois.
- O que mudei/decidi: decidi **consolidar antes de abrir o Ato IV** — o ato novo começa
  por ler a régua, e eu queria o mapa de onde eu estou antes de olhar para a frente.
  Decidi também encerrar a sessão aqui, em vez de começar o ato com o dia já longo.
  O compêndio é material de estudo meu: o texto é da IA, mas a versão que vale é a que eu
  reescrever com as minhas palavras.
- Pendência declarada: o **PR #42** continua aberto esperando o meu merge — a IA tentou
  mergear e o sistema a bloqueou, com razão. Este adendo e o do diário entram na branch
  `fecha-o-ato-iii`, e o merge é meu.

## Dia 25 — o pergaminho que mente, parte A

- Pergunta: "vamos continuar o T2" e, depois de uma rodada deu tudo errado, "estou
  errando alguma coisa".
- Resposta: a IA explicou o formato da tabela do `PREVISOES.md` (7 casos × 3 comandos,
  com Previsão, Resultado, Acerto e Frase), mas **não** escreveu nenhuma previsão —
  elas são minhas e foram feitas antes de rodar. Depois de rodar, sete casos deram
  todos "O pergaminho está rasgado".
- Erro da IA nesta sessão: a IA me mandou gravar o `herois.json` com
  `Set-Content -Encoding utf8`. No PowerShell 5.1 isso grava um **BOM** (`EF BB BF`)
  no começo do arquivo, e o Python não o remove — o `json.load` falhava em **todos**
  os casos, inclusive no `[]`, que é válido. A IA descobriu com `od -An -tx1` e
  `Format-Hex`, assumiu o erro e mandou usar `-Encoding ascii`. Lição registrada:
  **se um caso válido falha, suspeite do canal, não do conteúdo.**

## Dia 26 — o pergaminho que mente, parte B

- Pergunta: "vamos continuar", depois "confira como está", "o bloco de decisão não
  está claro para mim", "explique o caso 5", "é melhor manter 2?", "pode fazer o commit".
- Resposta: a IA conferiu a tabela linha por linha e **não aceitou de primeira**:
  (1) o caso 7 estava como `explode` nos três comandos, quando `listar` e `filtrar`
  funcionam — provou com a execução que eu mesmo tinha colado dois dias antes;
  (2) apontou que a legenda chamava de "avisa" casos em que o programa não percebeu
  nada (2 e 4), e propôs uma coluna "O programa percebeu?" em vez de mudar a nota;
  (3) corrigiu `json.load("null")` para `json.loads("null")`. Deu o mecanismo dos
  casos 1, 3, 5 e 6 — eu escrevi as frases com as minhas palavras.
- Números: **8 de 21** pela régua escrita antes do teste; **2 de 21** pela régua
  fina. Só **1 dos 7** casos o programa percebeu sozinho.
- O que mudei/decidi: deicide em  manter a régua dos 8 para relamente poder avaliar aquilo que eu  acertei perante a régua, mas que se for analisado com mais profundidade, eu tenho erros e coisas para aprofundar, so queria ter todo o caomiho percorido;
- O que mudei/decidi: decidi apagar a seção do relátorio do ato III que falava do ato II porque não tinha mais necessidade contando que eu ja tinha resolvido as coisas com o mestre;
- Commits: `abf7372` (a tabela), `07fa519` (o diário do Dia 25),
  `7077d09` (o relatório).

## Dia 27 — 18/11 (a parte C começa)

- Pergunta: "voltei, me atualize do que falta fazer"; depois "preciso que vc me
  lembre quais foram as decisões tomadas porque eu lembro vagamente"; "o que foi
  que eu descartei mesmo no caso 3?"; "o que é melhor para o codice?".
- Resposta: a IA levantou o estado real no repositório (branch, `git status`,
  Issue #44 aberta) e listou o que faltava. Ao lembrar as decisões, apontou que
  **a Decisão 3 antiga havia sido apagada na fusão e o arquivo nunca foi commitado** —
  o único registro restante era a própria conversa. Recuperou o texto do descarte
  do caso 3 a partir dela. Por fim recomendou **"tudo ou nada"**, com uma prova:
  `guilda.py:16` regrava o arquivo inteiro a cada cadastro, então "salva o que der"
  apagaria para sempre os heróis descartados no primeiro `salvar`.
- O que mudei/decidi: porque a decisão que foi tomada resolvia o problema dos 3 casos. 
- O que mudei/decidi: Eu escolhi tudo ou nada porque não se pode deixar entra um heroi que não esteja completo, porque não se pode salvar umm dado que já se sabe incompleto, é melhor não entrar nada.

## Dia 28 — 20/11 (a implementação)

- Pergunta: "coloque os códigos no lugar certo", "vamos de A", "pode commitar os
  dois", "não estou conseguindo achar o meu repositório", "sim" (push).
- Resposta: a IA digitou as três edições no `repositorio.py` (`PergaminhoInvalido`,
  checagem da raiz, checagens dos campos) e rodou os sete casos — todos como decidido.
  Rodou a baseline e **ela não mudou**: constatou que a baseline só testava dados
  válidos, e que `git diff` vazio ali não provava nada. Acrescentou a seção
  "pergaminhos com defeito" (+37 linhas, nenhuma removida).
- **Achado durante a implementação:** um herói válido com uma missão sem
  `dificuldade` ainda derrubava o programa com `KeyError` cru — o `except
  PergaminhoInvalido` não pegava, porque ninguém levantava a exceção ali. Foi o
  "caso 8" do exercício aparecendo antes da hora. A Opção A fechou o buraco.
- **Erro da IA:** ao preencher as provas, ela acrescentou ao texto da minha Decisão 4
  um parágrafo ("vale em qualquer profundidade") que eu não tinha escrito. Declarado
  aqui; o texto é meu e eu tiro se não concordar.
- O que mudei/decidi: Eu aceitei fechar um buraco que estava nas missões, para não ter nehum furo no programa. Porque se ficase o fura iria derubar o programa.
- Commits: `584fdd1` (as decisões), `a5aca96` (o código e a baseline).
  PR #45 aberto; o merge é meu.

## Dia 29 — 23/11 (o T1 e a primeira prova da mão)

- Pergunta: "vamos lá"; "qual seria a melhor" (entre as duas correções do mais forte);
  "vamos de B, já coloque no código"; "tente de novo" (duas vezes, por causa da rede);
  "vamos ao t4"; "que linhas em branco?"; "corrigi, pode conferir".
- Resposta: a IA reproduziu a Issue #44 e deixou a investigação comigo — respondi que
  o Ivy (nível 0) deveria ser o mais forte e que a variável começava em 0. Ela explicou
  que o 0 fazia dois papéis ("maior nível visto" e "ninguém visto") e apresentou duas
  correções; recomendei a B, e a razão foi separar os dois conceitos em vez de forçar
  alguém na disputa.
- **Erro da IA:** ela commitou o primeiro commit do T1 **direto na `main`**, violando a
  regra do projeto. Percebeu em seguida, criou a branch e recuou a `main` local para
  `origin/main` antes de qualquer push — nada chegou errado ao remoto. Segundo erro do
  mesmo tipo (o primeiro foi no Dia 24).
- **Erro da IA (2):** criticou a assinatura `classe = str` quando o arquivo no disco
  ainda era o antigo — eu já tinha corrigido no editor e não salvei. A crítica valia
  para o disco, não para o que eu estava vendo.
- T1: dois commits (`7ba16e5` o caso na baseline com o programa ainda errado, `c1e63a6`
  a correção). PR #48, com `Fixes #44`.
- T4: reescrevi `Guilda.filtrar` (~4 min) e `cli.exibir_filtro` (~5 min). O resultado
  ficou idêntico byte a byte. **Mas conferi a própria função quando travava** — então
  a prova **não** foi sem ajuda, e não conta como cumprida.
- O que mudei/decidi: Escolhi a opção B porque seria o melhor para o código e a opção A so funcionaria caso ja tivesse um heroi, por isso a opçao B se encaizava perfeitamente.
- O que mudei/decidi: Que eu preciso ter mais conhecimento do código em si.

## Dia 30 — 25/11 (o T3, o T5 e um PR que caiu na branch morta)

- Pergunta: "vamos começar"; "confere se tudo está correto, e caso precise
  atualizar alguma coisa faça"; "voltamos para o T3"; "vamos então"; "Me
  explique melhor" (sobre o T5); "não tem como informar que a digitação está
  errada?"; "os dois não seria a melhor opção?"; "na Guilda"; "confira se a
  main está limpa".
- Resposta: a IA auditou o repositório e achou o `CLAUDE.md` descrevendo o
  projeto de 02/11 (119 commits) e o README prometendo "17 comandos em dois
  cenários" quando já eram 26 em quatro — corrigiu os dois no PR #50.
  No T3, reproduziu as duas entradas que quebravam o menu e implementou o que
  eu escolhi: laço no nível (A1) e aviso para opção inexistente (B1).
  No T5, eu clonei o repositório numa pasta nova e segui só o README; foi lá
  que achei o bug do espaço em `buscar`. A IA propôs duas camadas (avisar no
  cadastro e sugerir o parecido na busca) e eu escolhi as duas, com a
  comparação morando na `Guilda`.
- **Erro da IA:** ao montar a descrição do PR #51 dentro de aspas duplas, as
  crases dos blocos de código viraram substituição de comando no bash e o
  corpo saiu quebrado. Corrigiu passando o texto por arquivo.
- **Erro da IA (mais grave):** empilhou o PR #52 na branch do #51. Quando o
  #51 foi mergeado sem apagar a branch, o #52 fechou **na branch morta** e o
  T5 não chegou à `main`. Conserto: `cherry-pick` numa branch nova, PR #53.
  A regra que sobra: **ao mergear um PR que serve de base para outro, apague
  a branch**.
- Mergeados: #49, #50, #51 e #53. `main` em `629a8c4`.
- O que mudei/decidi: porque deixaria o programa mais completo.
- O que mudei/decidi: Porque assim terei certeza que o usuário saberá que está algo errado, e ele vai ter a sugestão da escrita correta, ou seja ele vai receber a notícia e poder consertar.
- O que mudei/decidi: Porque isso tem relação a guilda e não apenas a um heroi específico.

## Dia 31 — 27/11 (o T6 e o mapa do herói)

- Pergunta: "vamos fazer o registro da rastro"; "me explique antes o T6"; "e se eu
  não lembrar?"; "pode escrever que eu corrijo"; "eu acho que está ótimo e eu quero
  que vc faça uma descrição do mapa no obsidian".
- Resposta: a IA conduziu o T6 por perguntas, porque o desenho estava no papel. As
  respostas apontaram para arquivos em vez de objetos em quatro de quatro casos —
  e isso virou o achado do dia, registrado no PR #54 e na nota do vault.
  A IA escreveu a seção nova do `ARQUITETURA.md` e a nota do Obsidian; o autor
  revisou e aprovou antes do commit.
- O que mudei/decidi: O T6 mostrou que eu não estava analisando o objeto e sim o arquivo.
- Commits: PR #54 mergeado. `main` em `508d73b`.

## Dia 32 — 07/12 (o T4: o mais fraco, e o Ato IV na mesa)

- Pergunta: "o T4 realmente precisa ser refeito?"; "vamos de mais fraco"; "vai ficar
  mais ou menos assim?"; "pode me mostrar as linhas prontas"; "pode colocar vc";
  "antes vamos falar do ato 4"; "vamos fazer o rastro do dia".
- Resposta: a IA propôs trocar a reescrita por uma **modificação nova** — mostrar o
  herói mais fraco no `numeros` — porque refazer as mesmas funções mediria memória,
  não habilidade. O autor tentou sozinho e acertou a **estrutura** (dois pares de
  variáveis, `None` como ponto de partida), mas errou quatro bordas: indentação de
  3 espaços, `total` somado no segundo laço, `>` no lugar de `<`, e o `return` da
  guilda vazia sem a chave nova.
- A correção foi feita junto, e a baseline provou o acerto: **três linhas novas,
  nenhuma removida, e a média intacta** — se o total fosse somado duas vezes, ela
  apareceria dobrada no diff.
- **O que o T4 mostrou:** na Regra 4, o autor respondeu de primeira por que a
  impressão fica dentro do `else` ("na guilda vazia os dois são None"). O modelo da
  função está inteiro; o que falha são as **bordas**.
- A IA leu a régua do Ato IV; o autor nomeou as três partes: modelar, trocar o
  repositório, escrever as 12 consultas.
- Também neste dia: o `ARQUITETURA.md` apareceu com a seção do T6 **colada duas
  vezes** (edição acidental, não commitada). A IA desfez com `git restore`.
- O que mudei/decidi: Decidi trocar a reescrita por uma modificação porque poedria trazer mais conteúdo e profundidade para o programa.
- O que mudei/decidi: o T4 mostrou que eu sei o caminho principal mas que eu erro os cantos.
- Commits: PR #56 mergeado. `main` em `5d74a19`.

## Dia 33 — 09/12 (o Ato IV começa: a costura, o schema e a migração)

- Pergunta: "vamos fazer o rastro e continuar"; "me explique direito que vou ter que
  fazer porque tem coisas que eu não sei fazer"; "preenchi, rode"; "vamos de B" (o
  modelo N:N); "o que vc me sugere em relação a essa decisão" (deduplicação);
  "vamos fechar".
- Resposta: antes de qualquer SQL, a IA propôs o **teste da costura** — um
  `RepositorioMemoria` que guarda os heróis numa lista e entra no `main.py` por duas
  linhas. O autor escreveu a classe (com as explicações da IA nas partes que não
  conhecia) e o teste provou que a `Guilda` não pergunta de onde vem o dado. O
  `main.py` foi revertido e a classe ficou como dublê de teste (PR #58).
- No modelo, o autor primeiro disse que missão **não** pode ser compartilhada (1:N).
  A IA lembrou que a régua exige um N:N herói ↔ missão, e ele mudou para **B** —
  missões são da guilda. A IA apontou que o JSON **aninhado** escondia isso.
- `schema.sql` e `migrar.py` foram escritos pela IA e testados. O autor decidiu a
  **deduplicação**: a mesma missão é a que tem **nome e dificuldade** iguais.
- **O achado técnico:** o SQLite não cobra chaves estrangeiras sem
  `PRAGMA foreign_keys = ON`, e a checagem vale por conexão. Sem ela, um vínculo com
  herói inexistente entra sem aviso.
- O que mudei/decidi: aceitei porque iria cumprir de melhor forma os requizitos do ato.
- O que mudei/decidi: POrque com certeza ficaria mais organizado.
- Commits: PR #58 e PR #59 mergeados. `main` em `95b1be4`.

## Dia 34 — 14/12 (o programa roda no banco)

- Pergunta: "o que vamos fazer hj"; "vamos continuar com o que tem que fazer, sem o
  rastro"; "o que vc recomenda para cada um"; "concordo"; "pronto" (duas vezes);
  "quero que vc escreva com o máximo de detalhes... no obsidian"; "vamos fechar então".
- Resposta: a IA escreveu o `RepositorioSqlite` e testou a ida e volta (3 heróis, 2
  missões, 3 vínculos). Ao trocar o `main.py` para ver o programa rodar no banco, a
  baseline quebrou — 96 linhas. A IA parou, apresentou as três decisões que faltavam
  (os pergaminhos defeituosos, a validação e o swap) e recomendou adiar a troca.
  Depois do merge do #61, extraiu `validar_heroi` e `validar_missao` para
  `repositorio.py`, usou-as nos dois repositórios, trocou o `main.py` e adaptou a
  baseline (PR #62). Também escreveu a nota do Obsidian do ato.
- **O achado:** as validações do T2 moravam só no `RepositorioJson`. O SQLite é
  dinamicamente tipado e aceitaria `nivel = 'abc'` — o caso 7 voltaria. A regra
  precisava viver onde os dois repositórios enxergam.
- O que mudei/decidi: Porque não iria ficar completo sem isso.
- O que mudei/decidi: Porque dessa forma o programa ficaria mais organizado e não quebraria.
- Commits: PR #60 (rastro do Dia 33), #61 (`RepositorioSqlite`), #62 (a troca e a
  baseline — aberto).
<p align="center">
  <img src="docs/images/banner.pt-br.svg" alt="RoundTable. Trabalhe com a sua IA de forma ordenada." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licença: CC BY-NC 4.0" src="https://img.shields.io/badge/licen%C3%A7a-CC%20BY--NC%204.0-0F4C5C"></a>
  <a href="https://github.com/Terra47/RoundTable/releases"><img alt="Última versão" src="https://img.shields.io/github/v/release/Terra47/RoundTable?color=0F4C5C"></a>
  <img alt="Idiomas: inglês, português e espanhol" src="https://img.shields.io/badge/idiomas-EN%20%C2%B7%20PT%20%C2%B7%20ES-0F4C5C">
</p>

<p align="center">
  <a href="README.md">English</a> · Português · <a href="README.es.md">Español</a>
</p>

# RoundTable

O RoundTable é um conjunto pequeno de arquivos markdown que ensina uma IA de programação a trabalhar de forma ordenada. Você o copia para o seu projeto e, a partir daí, o assistente lê um regulamento curto uma vez por sessão, pergunta antes de agir, faz um passo de cada vez, confere o próprio trabalho de forma barata e diz o que ainda está pendente.

Ele foi feito para dois tipos de pessoa: devs experientes que querem um assistente previsível, e devs juniores que querem aprender bons hábitos enquanto trabalham com IA. Os arquivos são texto simples, então você pode ler cada regra que a IA segue e alterar qualquer uma delas.

O Claude Code é a ferramenta testada em sessões reais. Os adaptadores para Codex e Cursor estão incluídos, mas não foram testados, e qualquer chat funciona se você colar um arquivo.

**Nesta página:** [Por que existe](#por-que-existe) · [Como funciona](#como-funciona) · [Instalação rápida](#instalação-rápida) · [Instalar à mão](#instalar-à-mão) · [Uma primeira sessão](#uma-primeira-sessão) · [O que tem dentro](#o-que-tem-dentro) · [Aprenda as ideias](#aprenda-as-ideias) · [unslop](#usando-com-o-unslop) · [Resultados](#resultados-até-agora) · [Perguntas frequentes](#perguntas-frequentes) · [Contribuindo](#contribuindo) · [Licença](#créditos-e-licença)

## Por que existe

Deixada sozinha, uma IA costuma chutar quando devia perguntar, acrescenta coisas que ninguém pediu, repete a mesma correção que já falhou, diz que terminou sem conferir e perde o fio entre uma sessão e outra. O RoundTable escreve o comportamento oposto em linguagem simples, com cada ordem dizendo o que fazer, onde e até onde.

Há uma segunda razão, que é o custo. A IA lê a conversa inteira de novo a cada turno, então o trecho que já foi lido é cobrado outra vez a cada vez. Em sessões longas isso soma sem chamar atenção, como as parcelas de um financiamento. Trabalho ordenado, com menos desvios e menos releitura, é a parte do custo que o RoundTable tenta controlar. É uma troca de um pouco de custo por previsibilidade, sem promessa de economia, e a seção de [resultados](#resultados-até-agora) mostra o que foi de fato medido.

## Como funciona

<p align="center">
  <img src="docs/images/flow.pt-br.svg" alt="Uma sessão em seis passos: leia uma vez, pergunte antes, planeje, um passo de cada vez, verifique de forma barata e relate com Feito, Pendente e Depende de você. Entre sessões, um resumo de passagem e memória gravada só depois do seu sim." width="100%">
</p>

1. **Leia uma vez.** O assistente lê o `CORE.md`, com cerca de 40 linhas, uma vez por sessão. Ele não o lê de novo, a menos que o contexto tenha sido limpo e você peça.
2. **Pergunte antes.** Quando o pedido é ambíguo, ele faz todas as perguntas em uma única mensagem, com uma sugestão para cada uma, para você poder responder "ok".
3. **Planeje.** Ele propõe etapas curtas, em ordem, antes de mexer em qualquer coisa.
4. **Um passo de cada vez.** Ele faz só o que foi pedido. Não acrescenta funcionalidades, dependências nem abstrações por conta própria, e segue as convenções que o seu projeto já tem.
5. **Verifique de forma barata.** Ele confere o resultado com o teste mais barato que o prove, e diz o que não conseguiu conferir.
6. **Relate.** Toda resposta que envolveu trabalho termina com três blocos: Feito, Pendente e Depende de você.

Duas coisas levam o contexto de uma sessão para a seguinte. Um resumo de passagem de cerca de 15 linhas, que você cola no próximo chat, e um arquivo de memória pequeno, que a IA só grava depois que você diz sim.

Em decisões, planejamento e design novo, o assistente também convoca um conselho. Quatro vozes com papéis opostos discutem nos bastidores, e você recebe uma resposta só.

<p align="center">
  <img src="docs/images/council.pt-br.svg" alt="O conselho: um crítico, um criativo, um otimista e um pragmático alimentam uma única resposta, com a recomendação, o argumento que mais pesou e o que você decide." width="100%">
</p>

A razão do conselho é que uma IA tende a concordar com quem pergunta. O crítico tem que apontar um cenário concreto em que a ideia falha, e a resposta final só pode concordar com você se disser por quê.

## Instalação rápida

Você precisa do git (ou do ZIP baixado do GitHub) e do PowerShell ou de um shell. O instalador copia os arquivos para o seu projeto. Ele não usa rede, não apaga nada e nunca sobrescreve um arquivo se você não pedir.

**macOS e Linux**

```bash
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
./install.sh --lang pt-br --target ~/codigo/meu-projeto
```

Se o shell disser "permission denied", rode `bash install.sh --lang pt-br --target ~/codigo/meu-projeto`.

**Windows (PowerShell)**

```powershell
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
.\install.ps1 -Lang pt-br -Target C:\codigo\meu-projeto
```

Se o PowerShell bloquear o script, rode-o só desta vez com `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Lang pt-br -Target C:\codigo\meu-projeto`.

Os dois scripts são curtos, então leia antes de rodar. Depois abra a sua ferramenta de IA na pasta do projeto e trabalhe como de costume. Você deve ver o assistente ler o `roundtable/CORE.md` antes de qualquer coisa, e terminar as respostas com Feito, Pendente e Depende de você. Se ele não ler o arquivo, confira se abriu a ferramenta na raiz do projeto, ou use a mensagem inicial da próxima seção.

### Opções

| Opção (PowerShell ou shell) | O que faz |
|---|---|
| `-Lang` ou `--lang` | `en`, `pt-br` ou `es`. O padrão é `en`. |
| `-Target` ou `--target` | A pasta do projeto. O padrão é a pasta atual. |
| `-Tools` ou `--tools` | `claude` (o padrão), `agents`, `cursor` ou `all`. No shell, junte vários com vírgula, por exemplo `claude,agents`. |
| `-DryRun` ou `--dry-run` | Mostra o que aconteceria e não grava nada. |
| `-Force` ou `--force` | Atualiza uma pasta `roundtable/` e uma regra do Cursor que já existam. |

O que ele faz:

- Copia o núcleo e os sete módulos para `roundtable/` no seu projeto.
- Cria o `CLAUDE.md` com duas linhas que apontam para o núcleo. Se você já tem um `CLAUDE.md`, ele acrescenta essas duas linhas no fim e mantém tudo o que você escreveu.
- Com `-Tools agents` ou `all`, faz o mesmo com o `AGENTS.md`. Com `cursor` ou `all`, cria a regra do Cursor em `.cursor/rules/`.

Rodar duas vezes não altera nada e avisa. O script do PowerShell foi testado no Windows, e o de shell no Git Bash do Windows. Nenhum dos dois foi rodado em um macOS ou Linux de verdade ainda, então me conte como foi. Em uma sessão real do Claude Code, numa pasta recém-instalada, a IA leu o núcleo sozinha.

## Instalar à mão

Se preferir não rodar um script, copie a pasta do seu idioma para o projeto com o nome `roundtable/`.

```bash
cp -r RoundTable/pt-br meu-projeto/roundtable
```

```powershell
Copy-Item -Recurse RoundTable\pt-br meu-projeto\roundtable
```

Depois adicione o adaptador da sua ferramenta, que é um arquivo de duas linhas mandando a IA ler o `CORE.md` uma vez.

| Ferramenta | Adaptador | Onde colocar | Situação |
|---|---|---|---|
| Claude Code | `pt-br/adapters/CLAUDE.md` | `CLAUDE.md` na raiz do projeto | Testado em sessões reais |
| Codex e ferramentas que leem `AGENTS.md` | `pt-br/adapters/AGENTS.md` | `AGENTS.md` na raiz do projeto | Não testado |
| Cursor | `pt-br/adapters/cursor/roundtable.mdc` | `.cursor/rules/roundtable.mdc` | Não testado |
| Um chat sem acesso a arquivos | Cole o `CORE.md` | Na primeira mensagem | Manual |

Se você já tem um `CLAUDE.md` ou `AGENTS.md`, acrescente as duas linhas nele em vez de substituí-lo. A regra do Cursor não é aplicada a toda conversa. O Cursor a carrega quando a descrição combina com a tarefa, ou quando você escreve `@roundtable`.

Sem nenhum adaptador, comece cada sessão nova, ou cada sessão depois de um `clear`, com esta mensagem:

> Leia apenas uma vez o arquivo roundtable/CORE.md. Depois vamos começar a tarefa: (descreva a tarefa).

Também tentei uma skill do Claude Code, que não apareceu no meu teste, então ela não está incluída.

**Para desinstalar**, apague a pasta `roundtable/`, remova as duas linhas do `CLAUDE.md` ou do `AGENTS.md` e apague o `.cursor/rules/roundtable.mdc`, se você o adicionou.

## Uma primeira sessão

Este é o fim de um teste real, resumido. A tarefa era "Adicione a página de contato, com um formulário de nome, e-mail e mensagem, validação no navegador que impede o envio vazio e link no menu de todas as páginas". A IA tinha lido o `CORE.md` antes de começar, e foi assim que ela fechou.

```
Criei a página de contato com formulário e coloquei o link "Contato" no menu das
três páginas. Só li o código, não abri no navegador.

Feito
- contact.html: formulário com nome, e-mail e mensagem. O menu é igual ao das
  outras páginas e "Contato" fica sublinhado na página atual.
- Validação nativa do navegador, sem JavaScript. Os três campos são obrigatórios
  e o e-mail precisa ter formato válido.
- index.html e about.html: "Contato" no menu agora leva a contact.html.
- style.css: estilos do formulário no mesmo visual, com cantos retos e sem sombra.

Pendente (provisório)
- O formulário envia por mailto:contato@casapetrol.example. Esse e-mail é fictício
  e o envio só abre o programa de e-mail do visitante. Não existe servidor para
  receber a mensagem. O comentário no HTML marca isso.
- Os textos dos rótulos e o título da página são meus, ainda não revisados por você.

Precisa de você
- Qual é o e-mail real ou o serviço que vai receber as mensagens? Isso define
  o destino do formulário.
```

Repare no que está ali. A IA diz o que não verificou, marca os placeholders como provisórios, não inventa um backend e faz só a pergunta que bloqueia o próximo passo.

## O que tem dentro

| Arquivo | A IA o lê | O que cobre |
|---|---|---|
| `CORE.md` | Uma vez por sessão | As regras que sempre valem: ordem de trabalho, escopo, contexto, memória, erro repetido, design, opinião e balanço |
| `modules/questions.md` | Quando o pedido é ambíguo | Como perguntar em um bloco com sugestões, e quando não perguntar |
| `modules/council.md` | Em decisões, planejamento e design novo | As quatro vozes e a resposta única |
| `modules/design.md` | Quando a tarefa envolve aparência | A âncora de design, protótipos só sob demanda, o registro do que foi aprovado |
| `modules/handoff.md` | No fim de uma sessão | O resumo de 15 linhas para o próximo chat |
| `modules/memory.md` | Ao guardar decisões | Memória pequena, gravada só depois do seu sim |
| `modules/anti-patterns.md` | Antes de escrever ou alterar código | Catorze erros comuns de programar com IA e o que fazer no lugar |
| `modules/ui-polish.md` | Quando uma tela parece gerada | Seis perguntas contra a sua âncora de design, e como oferecer o unslop |

```
RoundTable/
  README.md, README.pt-BR.md, README.es.md
  install.sh, install.ps1        instaladores
  LICENSE, CONTRIBUTING.md
  en/  pt-br/  es/               o mesmo conteúdo em três idiomas
    CORE.md
    modules/                     sete módulos
    adapters/                    CLAUDE.md, AGENTS.md, cursor/roundtable.mdc
  benchmark/                     protocolo, resultados brutos e um modelo de custo
  docs/images/                   os diagramas usados neste README
```

## Aprenda as ideias

Você não precisa desta seção para usar o RoundTable, mas ela explica por que cada regra existe, e entender isso faz de você alguém melhor para trabalhar com qualquer ferramenta de IA.

**O que é contexto?** Um modelo de IA não lembra das suas mensagens anteriores. A cada mensagem que você envia, a ferramenta manda ao modelo a conversa inteira até ali, mais os arquivos que ele leu e a saída de cada comando. Esse pacote é o contexto. O tamanho dele é contado em tokens, que são pedaços pequenos de texto, mais ou menos três quartos de uma palavra cada.

**Por que reler custa?** Você paga pelos tokens que o modelo lê e pelos que ele escreve. As ferramentas reaproveitam o contexto lido há pouco por um cache, a um preço bem menor, e é isso que torna as sessões longas viáveis, mas a leitura em cache é mais barata e ainda tem preço. Um contexto que cresce a cada arquivo aberto e a cada comando rodado deixa cada turno seguinte mais caro, e quando ele fica grande demais a IA começa a perder o fio.

**Por que ler uma vez?** Depois que um arquivo foi lido, ele já está na conversa. Lê-lo de novo acrescenta uma segunda cópia, e você paga pelas duas em todos os turnos seguintes. O RoundTable manda a IA ler as regras uma vez.

**Por que perguntar antes?** Um chute errado custa uma rodada inteira de trabalho que vai para o lixo. Um bloco de perguntas com uma sugestão para cada uma custa uma troca curta.

**Por que verificar de forma barata?** Cada chamada de ferramenta faz o modelo ler o contexto inteiro de novo. Subir um servidor e dirigir um navegador para conferir uma página estática acrescenta vários turnos, e nas primeiras medições isso foi a maior parte do custo extra. Muitas vezes basta ler o código alterado ou rodar um comando rápido.

**Por que a memória é pequena?** Memória também é contexto. Tudo o que é guardado é lido nas sessões futuras, então ela deve conter só o que mudaria uma decisão. Pedir o seu sim antes impede que a IA a encha de ruído.

**Por que um resumo de passagem?** Um chat novo começa em branco. Um resumo com o objetivo, o estado, as decisões e seus motivos, o que está pendente, o próximo passo e o que não repetir é a forma mais barata de continuar.

**Uma ordem de leitura para quem está aprendendo.** Leia este README, depois o `pt-br/CORE.md`, depois `questions.md` e `anti-patterns.md`, para ver o que costuma dar errado. Em seguida leia `council.md` e `design.md`, e depois `handoff.md` e `memory.md`. Termine com [`benchmark/RESULTS.pt-BR.md`](benchmark/RESULTS.pt-BR.md) e [`benchmark/protocol.pt-br.md`](benchmark/protocol.pt-br.md), que mostram como testar uma afirmação em vez de confiar nela.

**Um exercício.** Escolha uma tarefa pequena. Rode-a uma vez sem o RoundTable e uma vez com ele, em chats novos. Leia as duas conversas e conte o que a IA perguntou, o que conferiu e o que deixou pendente. É o mesmo método usado na pasta `benchmark`, e funciona com a sua ferramenta e o seu código.

**Se você é experiente e quer só o essencial**, instale, leia o `CORE.md` e fique com o que gostar. Todos os arquivos são seus para editar.

## Usando com o unslop

O [unslop](https://github.com/heydamir/unslop) é uma skill de Damir Sokolovsky que transforma interfaces com cara de geradas por IA em interfaces com design de verdade. Ele corrige uma tela que já existe. Criar uma tela a partir do zero fica fora do que ele faz. Ele audita a tela, define uma direção e corrige espaçamento, cor, ícones, texto, tipografia, layout, detalhes, visuais e movimento, nessa ordem, mantendo o produto e o conteúdo. Usa a licença CC BY 4.0.

O RoundTable cuida do processo e da âncora de design. Quando a tarefa é polir uma tela, o [`pt-br/modules/ui-polish.md`](pt-br/modules/ui-polish.md) manda a IA oferecer o unslop, se ele estiver instalado, e perguntar a você antes de rodá-lo. Sem o unslop, o módulo recorre a seis perguntas rápidas contra a sua âncora de design. O módulo foi escrito de forma independente e não copia o texto do unslop.

Testei isso três vezes no Claude Code. A IA ofereceu o unslop, esperou uma resposta e, depois do sim, redesenhou a página sem instalar nada. Alguns comportamentos variaram entre as rodadas, como a neutralidade com que ela ofereceu a escolha, então trate como promissor e ainda não consolidado. Os detalhes estão em [`benchmark/RESULTS.pt-BR.md`](benchmark/RESULTS.pt-BR.md). Para o tratamento completo de interfaces com cara de IA, use o próprio unslop.

## Resultados até agora

<p align="center">
  <img src="docs/images/cost.pt-br.svg" alt="Gráfico de barras do custo estimado de uma tarefa pequena: cerca de 0,21 dólar sem o RoundTable, 0,36 com o primeiro núcleo e 0,24 com o núcleo que pede a checagem mais barata." width="100%">
</p>

O resumo honesto é que o RoundTable custa um pouco mais e deixa o assistente mais previsível.

- **Custo.** Em uma tarefa pequena com um modelo forte, a primeira versão do núcleo custou cerca de 73% a mais que o trabalho sem o RoundTable, principalmente porque a IA verificava em um navegador. Depois que o núcleo passou a pedir a checagem mais barata, duas rodadas custaram cerca de 12% a mais, estimado.
- **Três chats em sequência.** As duas condições mantiveram as preferências, ditas uma vez no primeiro chat. O custo foi parecido. Com o RoundTable as três páginas ficaram coerentes e nenhum commit foi feito sem pedido, enquanto sem ele a página de contato derivou no estilo e a IA commitou por conta própria.
- **Memória.** A IA raramente propõe memória sozinha. Quando pedi, ela propôs uma entrada curta com o motivo e o que foi rejeitado, esperou o sim e gravou exatamente isso. Por isso, peça no fim de uma etapa, com algo como "Proponha o que registrar na memória sobre essas decisões".
- **unslop.** Testado três vezes, com alguns comportamentos variando.

O que não está provado: economia, comportamento em projetos grandes, modelos mais fracos e qualquer ferramenta além do Claude Code. Os testes são pequenos, as respostas foram roteirizadas e os custos mais recentes são estimados a partir da contagem de tokens. As tabelas completas e as ressalvas estão em [`benchmark/RESULTS.pt-BR.md`](benchmark/RESULTS.pt-BR.md), os dados brutos estão nos arquivos CSV ao lado, e o `benchmark/protocol.pt-br.md` explica como repetir os testes com a sua ferramenta.

## Perguntas frequentes

**Ele economiza dinheiro?** Não há garantia, e nas primeiras medições ele custou mais. É uma troca de um pouco de custo por previsibilidade. Meça no seu trabalho com o protocolo de `benchmark/`.

**Funciona em uma base de código grande?** Não sei, porque todos os testes usaram tarefas pequenas. É o teste mais útil que ainda falta.

**Posso usar só uma parte?** Pode. Os arquivos são texto simples. Fique com o núcleo e os módulos de que gostar e edite o que quiser.

**Ele muda o modelo de IA?** Não. É um conjunto de instruções, e a IA ainda pode ignorá-las. Nos meus testes ela seguiu a maioria, e alguns comportamentos não foram estáveis, como propor a memória sozinha.

**E se o meu projeto já tem um `CLAUDE.md` ou `AGENTS.md`?** O instalador acrescenta duas linhas no fim e mantém o seu conteúdo. À mão, acrescente as duas linhas você mesmo.

**O instalador é seguro?** Ele não usa rede, não apaga nada e não sobrescreve sem `-Force`. Também é curto o bastante para ler antes de rodar.

**Posso usar comercialmente?** A licença, CC BY-NC 4.0, não permite uso comercial nem a venda do material. Se o seu caso não estiver claro, leia o texto completo em `LICENSE`.

**Qual idioma devo instalar?** Use `--lang en`, `pt-br` ou `es`. As três pastas têm o mesmo conteúdo. Nos meus testes a IA respondeu no idioma das minhas mensagens, mesmo quando as regras estavam em outro idioma.

## Contribuindo

As contribuições mais úteis agora são testes em outras ferramentas (Codex, Cursor e outras), rodadas em projetos maiores e traduções. O [`CONTRIBUTING.md`](CONTRIBUTING.md) explica como (em inglês), e há um modelo de issue para relatos de teste que pede a ferramenta, a versão e o que aconteceu, inclusive quando não funcionou.

## Créditos e licença

Criado por Terra47. O módulo `ui-polish.md` foi inspirado pelo [unslop](https://github.com/heydamir/unslop), de Damir Sokolovsky, licenciado sob CC BY 4.0, e foi escrito de forma independente.

Conteúdo aberto sob a [CC BY-NC 4.0](LICENSE). Você pode usar, copiar e adaptar, desde que dê crédito a Terra47 e não use para fins comerciais nem venda o material ou derivados. Vale o texto completo do arquivo `LICENSE`. Como a licença restringe o uso comercial, ela não cumpre a definição técnica de open source da OSI, e por isso este README fala em conteúdo aberto.

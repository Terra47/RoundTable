# RoundTable

[English](README.md) · [Español](README.es.md)

Conjunto de arquivos markdown para orientar uma IA durante o desenvolvimento de software. A proposta é que ela leia o contexto uma única vez, pergunte antes de agir, guarde apenas o que importa e informe sempre o que ficou pendente.

A v1 já saiu. As minhas primeiras medições mostram que, em uma tarefa pequena, ele custa mais, embora uma mudança posterior no núcleo tenha reduzido esse custo em duas rodadas, então veja Custo medido mais abaixo. A pasta `benchmark/` traz o protocolo e os resultados.

## Origem
Cada vez que a IA relê o contexto, aquele trecho volta a ser cobrado em tokens. Em sessões longas a conta cresce sem chamar atenção, como as parcelas de um financiamento. O que me ajudou foi escrever instruções em ordem, com cada ordem dizendo o que fazer, onde e até onde.

Uma IA segue bem o que está escrito com clareza, e o RoundTable reúne esse texto.

## Uso
### Instalação rápida
Baixe ou clone este repositório e rode o instalador no seu projeto. Com as opções padrão, ele copia o núcleo e os módulos para `roundtable/` e cria o `CLAUDE.md`, ou acrescenta duas linhas ao seu, se ele já existir. Depois é só abrir o Claude Code no projeto e trabalhar como de costume, porque a IA lê o núcleo sozinha.

Windows (PowerShell):
```powershell
.\install.ps1 -Lang pt-br -Target C:\caminho\do\seu\projeto
```

macOS e Linux:
```bash
./install.sh --lang pt-br --target ~/caminho/do/seu/projeto
```

Acrescente `-Tools all` (ou `--tools all`) para criar também o `AGENTS.md` do Codex e a regra do Cursor. Acrescente `-DryRun` (ou `--dry-run`) para ver o que aconteceria sem gravar nada. Nada é sobrescrito sem `-Force` (ou `--force`), e os scripts não usam rede nem apagam arquivos. Eles são curtos, então leia antes de rodar. O script do PowerShell foi testado no Windows, e o de shell foi testado no Git Bash do Windows, mas não em um macOS ou Linux de verdade. Em uma sessão real do Claude Code numa pasta recém-instalada, a IA leu o núcleo sozinha.

### À mão
Copie a pasta do seu idioma (`pt-br/`) para a raiz do projeto e renomeie para `roundtable/`. Em cada sessão nova, ou depois de um `clear`, envie esta mensagem.

> Leia apenas uma vez o arquivo roundtable/CORE.md. Depois vamos começar a tarefa: (descreva a tarefa).

A IA abre os arquivos de `roundtable/modules/` somente quando precisar, e também uma vez. Evite deixar o arquivo referenciado em toda mensagem, porque isso traz de volta o custo que se quer evitar.

### Para não digitar a mensagem toda vez
A pasta `adapters/` tem um arquivo pronto para cada ferramenta, e todos fazem a mesma coisa, que é mandar a IA ler o `CORE.md` uma vez.

- `AGENTS.md` vai na raiz do projeto e serve ao Codex e a outras ferramentas que o leem. Como é carregado em toda sessão, ele tem só duas linhas.
- `CLAUDE.md` vai na raiz do projeto e serve ao Claude Code, que o carrega em toda sessão. Se você já tem um `CLAUDE.md`, acrescente nele essas duas linhas.
- `cursor/roundtable.mdc` vai em `.cursor/rules/roundtable.mdc`. Ele não é aplicado em toda conversa, e o Cursor o carrega quando a descrição combina com a tarefa ou quando você escreve `@roundtable`.

Só o arquivo do Claude Code foi testado em uma sessão real, e nesse teste a IA leu o `CORE.md` sozinha e seguiu as regras. Os arquivos `AGENTS.md` e do Cursor seguem a mesma ideia, mas não foram testados. Também tentei uma skill do Claude Code, que não apareceu no meu teste, então ela não está incluída.

Sobre a memória, nos meus testes a IA raramente propôs guardar algo por conta própria. Quando eu pedi que ela propusesse o que registrar, ela propôs, no formato curto do módulo de memória, com o motivo e o que foi rejeitado, esperou o sim e depois gravou exatamente o que eu aprovei. Por isso, peça no fim de uma etapa, com algo como "Proponha o que registrar na memória sobre essas decisões". Isso foi testado uma vez.

## Duas trilhas
Quem já desenvolve e quer só o necessário pode ler o `CORE.md` e escolher os módulos que servirem. A IA tende a responder de forma mais técnica e direta.

Quem está aprendendo e quer construir bons hábitos pode ler tudo, na ordem da lista abaixo, e a IA passa a explicar o motivo de cada passo.

## Arquivos
```
README.pt-BR.md         visão geral e uso
README.md               o mesmo em inglês
README.es.md            o mesmo em espanhol
CONTRIBUTING.md         como adicionar uma tradução (em inglês)
install.ps1, install.sh instaladores para Windows, macOS e Linux
LICENSE                 CC BY-NC 4.0
en/                     o mesmo conteúdo em inglês
es/                     o mesmo conteúdo em espanhol
pt-br/
  CORE.md               regras que valem em toda sessão
  adapters/             arquivos prontos para Codex, Claude Code e Cursor
  modules/
    questions.md        como perguntar e ordenar tarefas
    council.md          quatro vozes opostas e uma resposta só
    design.md           âncora de design, protótipos sob demanda
    handoff.md          resumo para a próxima sessão
    memory.md           memória pequena, gravada com aprovação
    anti-patterns.md    erros comuns de vibecoding
    ui-polish.md        polimento visual e integração com o unslop
benchmark/              protocolo de medição, resultados e modelo de custo
```

## Princípios
A ideia é ganhar eficiência pela ordem do trabalho, sem pedir à IA que seja breve. O usuário decide e a IA sugere, pergunta e executa. A IA pode concordar quando explica o motivo. A memória só é gravada com aprovação, e o que está pendente fica sempre à vista.

## Custo medido
Fiz um primeiro teste no Claude Code com o Sonnet 5.5, em uma tarefa pequena (adicionar uma página de contato a um site de duas páginas), com duas rodadas sem o RoundTable e três com ele. As rodadas sem ele custaram US$ 0,19 e 0,23. As com ele custaram US$ 0,34, 0,36 e 0,39, cerca de 73% a mais na média.

Quase todo o custo extra veio do número de turnos, já que a leitura dos arquivos pesa pouco. Com o RoundTable a IA testou a página em um servidor local e no navegador, e cada chamada de ferramenta faz o contexto inteiro ser lido de novo. Em troca, ela entregou um resultado testado e avisou o que não tinha conferido, enquanto as rodadas sem ele não testaram nada. Ainda não sei se essa verificação evita defeitos que compensem o custo, porque nenhuma das cinco rodadas teve um erro de produto detectado.

Cinco rodadas em uma tarefa pequena com um modelo forte servem só como ponto de partida. Por isso eu vejo o RoundTable como uma troca de custo por previsibilidade, sem garantia de economia. Em tarefas pequenas e com um modelo forte ele pode não compensar, e o efeito em projetos longos, com várias sessões, só teve um primeiro teste pequeno, descrito abaixo. Os números brutos estão em `benchmark/results.csv`. Depois desse teste, o núcleo passou a pedir a checagem mais barata que prove o resultado e a não fazer perguntas quando nada impede o próximo passo. Medi duas rodadas dessa versão, descritas abaixo.

Com o núcleo alterado, rodei mais duas sessões. Elas custaram cerca de US$ 0,25 e 0,22 (estimados), perto das rodadas sem o RoundTable (0,19 e 0,23). A IA leu o núcleo e um módulo, verificou só a sintaxe do script e avisou que não abriu a página. Essas duas rodadas têm ressalvas. Foram iniciadas pela ferramenta de sessões do app, que acrescenta texto à primeira mensagem, uma delas fez um commit por conta própria, e o custo é estimado a partir dos tokens, sem leitura do `/usage`. Duas rodadas ainda são uma amostra pequena. Depois delas acrescentei ao núcleo uma linha que proíbe commit, push e publicação sem pedido do usuário, e essa versão não foi medida.

Também rodei um teste de várias sessões. As mesmas três tarefas (uma página inicial, uma página Sobre e uma página de contato) foram feitas em três chats novos, com as preferências ditas só no primeiro: sem sombras, sem gradientes e botões retos. Fiz uma rodada sem o RoundTable e uma com ele, colando um resumo de passagem entre os chats. Nenhuma das duas perdeu as preferências, com 0 violações no CSS segundo um script, e o custo foi quase o mesmo, cerca de US$ 0,73 e 0,76 (estimados, e o segundo inclui dois resumos de passagem). Sem o RoundTable, a IA podia ler o CSS que ela mesma tinha escrito, e isso carregava as preferências. Com o RoundTable, as três páginas ficaram coerentes entre si, enquanto sem ele a página de contato saiu com cabeçalho e fundo diferentes, e a IA fez um commit por conta própria no último chat. A memória nunca foi exercitada, porque a IA não propôs guardar nada, então só o resumo de passagem foi testado. Os resultados estão em `benchmark/results-multisession.csv`. Uma rodada por condição, iniciada pela ferramenta de sessões do app e com respostas roteirizadas, não basta para concluir nada.

O `benchmark/cost_model.py` é um modelo simples de uma sessão com cache. Uma versão anterior dele previa que o RoundTable acrescentaria de 3% a 9%, e ele subestimou o efeito porque supunha um prefixo de contexto de 15.000 tokens, enquanto o meu real ficou em torno de 86.000. Agora ele usa um prefixo maior e ainda não inclui os turnos extras da verificação, então use-o para simular os seus próprios números.

## Integração com o unslop
O [unslop](https://github.com/heydamir/unslop) é uma skill de Damir Sokolovsky que transforma interfaces com cara de geradas por IA em interfaces com design de verdade. Ele usa a licença CC BY 4.0 e foi a inspiração para o [`pt-br/modules/ui-polish.md`](pt-br/modules/ui-polish.md), que eu escrevi de forma independente e que não copia o texto dele.

Os dois se completam. O RoundTable cuida do processo e da âncora de design, e quando a tarefa é polir uma tela, o módulo manda a IA oferecer o unslop, se ele estiver instalado, e perguntar a você antes de rodá-lo. Essa é toda a integração. Eu a testei três vezes no Claude Code, com o unslop copiado para o projeto como skill. No primeiro teste, a IA leu o módulo, auditou uma página de teste montada com os vícios habituais de interface gerada por IA, ofereceu o unslop e esperou uma resposta, e depois do sim rodou o unslop e redesenhou a página sem instalar nada nem usar serviços de imagem. Ela não ofereceu registrar as novas decisões de design na memória, o que o módulo pede. A primeira foi uma única rodada, iniciada pela ferramenta de sessões do app, com respostas roteirizadas em vez de um usuário real. Depois apertei o módulo e repeti o teste duas vezes, uma pelo unslop e outra pelo checklist rápido. As duas melhoraram a página e nenhuma instalou nada. A IA ofereceu a escolha de forma neutra em uma rodada e empurrou para o unslop na outra, e ofereceu registrar as decisões na memória só pela metade em uma rodada e nada na outra, então esses dois comportamentos ainda não são estáveis. O caminho do unslop custou cerca de US$ 0,56 (estimado) e deu uma página mais rica, e o do checklist custou US$ 0,38 e deu uma página sóbria. Os números estão em `benchmark/results-unslop.csv`, e nada disso garante que os problemas visuais desapareçam. Para o tratamento completo de interfaces com cara de IA, use o próprio unslop.

## Roteiro
- [x] Etapa 0, descoberta
- [x] Etapa 1, v0 com o núcleo e os módulos básicos
- [x] Etapa 2, v1 com design, resumo de passagem, adaptadores por ferramenta, protocolo de medição e inglês
- [x] Etapa 3, primeiros resultados da medição e ajustes
- [x] Etapa 4, espanhol (revisado)
- [x] Etapa 5, integração com o unslop (testada três vezes, com respostas roteirizadas)
- [x] Teste de várias sessões (só o traspasso, uma rodada por condição)
- [ ] Mais idiomas, por contribuições

## Licença
Conteúdo aberto sob a [CC BY-NC 4.0](LICENSE). Você pode usar, copiar e adaptar, desde que dê crédito a Terra47 e não use para fins comerciais nem venda o material ou derivados. Vale o texto completo do arquivo LICENSE.

Como a licença restringe o uso comercial, ela não cumpre a definição técnica de open source da OSI, e por isso este README fala em conteúdo aberto.

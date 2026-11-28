# RoundTable

[English](README.md)

Conjunto de arquivos markdown para orientar uma IA durante o desenvolvimento de software. A proposta é que ela leia o contexto uma única vez, pergunte antes de agir, guarde apenas o que importa e informe sempre o que ficou pendente.

A v1 já saiu e eu ainda não medi quanto isso economiza. A pasta `benchmark/` traz um protocolo para testar isso.

## Origem
Cada vez que a IA relê o contexto, aquele trecho volta a ser cobrado em tokens. Em sessões longas a conta cresce sem chamar atenção, como as parcelas de um financiamento. O que me ajudou foi escrever instruções em ordem, com cada ordem dizendo o que fazer, onde e até onde.

Uma IA segue bem o que está escrito com clareza, e o RoundTable reúne esse texto.

## Uso
Copie a pasta do seu idioma (`pt-br/`) para a raiz do projeto e renomeie para `roundtable/`. Em cada sessão nova, ou depois de um `clear`, envie esta mensagem.

> Leia apenas uma vez o arquivo roundtable/CORE.md. Depois vamos começar a tarefa: (descreva a tarefa).

A IA abre os arquivos de `roundtable/modules/` somente quando precisar, e também uma vez. Evite deixar o arquivo referenciado em toda mensagem, porque isso traz de volta o custo que se quer evitar.

### Para não digitar a mensagem toda vez
A pasta `adapters/` tem um arquivo pronto para cada ferramenta, e todos fazem a mesma coisa, que é mandar a IA ler o `CORE.md` uma vez.

- `AGENTS.md` vai na raiz do projeto e serve ao Codex e a outras ferramentas que o leem. Como é carregado em toda sessão, ele tem só duas linhas.
- `CLAUDE.md` vai na raiz do projeto e serve ao Claude Code, que o carrega em toda sessão. Se você já tem um `CLAUDE.md`, acrescente nele essas duas linhas.
- `cursor/roundtable.mdc` vai em `.cursor/rules/roundtable.mdc`. Ele não é aplicado em toda conversa, e o Cursor o carrega quando a descrição combina com a tarefa ou quando você escreve `@roundtable`.

Só o arquivo do Claude Code foi testado em uma sessão real, e nesse teste a IA leu o `CORE.md` sozinha e seguiu as regras. Os arquivos `AGENTS.md` e do Cursor seguem a mesma ideia, mas não foram testados. Também tentei uma skill do Claude Code, que não apareceu no meu teste, então ela não está incluída.

## Duas trilhas
Quem já desenvolve e quer só o necessário pode ler o `CORE.md` e escolher os módulos que servirem. A IA tende a responder de forma mais técnica e direta.

Quem está aprendendo e quer construir bons hábitos pode ler tudo, na ordem da lista abaixo, e a IA passa a explicar o motivo de cada passo.

## Arquivos
```
README.pt-BR.md         visão geral e uso
README.md               o mesmo em inglês
LICENSE                 CC BY-NC 4.0
en/                     o mesmo conteúdo em inglês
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
benchmark/              protocolo de medição, resultados e modelo de custo
```

## Princípios
A economia vem da ordem do trabalho e não de pedir respostas curtas. O usuário decide e a IA sugere, pergunta e executa. A IA pode concordar quando explica o motivo. A memória só é gravada com aprovação, e o que está pendente fica sempre à vista.

## Custo estimado
Ler estes arquivos também custa tokens, então vale perguntar se o conjunto se paga. O `benchmark/cost_model.py` é um modelo simples de uma sessão com cache que responde a isso. Com as minhas suposições, o RoundTable acrescenta entre 3% e 9% ao custo de uma sessão, conforme o tamanho dela, e empata se evitar cerca de 2,5 releituras de um arquivo de 3.000 tokens, ou o equivalente em erros repetidos. Se a sua IA já se comporta bem, ele pode sair mais caro.

É uma estimativa feita com números que eu escolhi, não uma medição. Ela também supõe que o RoundTable realmente muda o comportamento da IA, e é essa parte que ainda precisa ser testada. Você pode alterar as suposições no início do script e rodá-lo com os seus próprios números.

## Roteiro
- [x] Etapa 0, descoberta
- [x] Etapa 1, v0 com o núcleo e os módulos básicos
- [x] Etapa 2, v1 com design, resumo de passagem, adaptadores por ferramenta, protocolo de medição e inglês
- [ ] Etapa 3, resultados da medição, mais idiomas e ajustes

## Licença
Conteúdo aberto sob a [CC BY-NC 4.0](LICENSE). Você pode usar, copiar e adaptar, desde que dê crédito a Terra47 e não use para fins comerciais nem venda o material ou derivados. Vale o texto completo do arquivo LICENSE.

Como a licença restringe o uso comercial, ela não cumpre a definição técnica de open source da OSI, e por isso este README fala em conteúdo aberto.

# RoundTable

Conjunto de arquivos markdown para orientar uma IA durante o desenvolvimento de software. A proposta é que ela leia o contexto uma única vez, pergunte antes de agir, guarde apenas o que importa e informe sempre o que ficou pendente.

A v0 está em construção e eu ainda não medi quanto isso economiza.

## Origem
Cada vez que a IA relê o contexto, aquele trecho volta a ser cobrado em tokens. Em sessões longas a conta cresce sem chamar atenção, como as parcelas de um financiamento. O que me ajudou foi escrever instruções em ordem, com cada ordem dizendo o que fazer, onde e até onde.

Uma IA segue bem o que está escrito com clareza, e o RoundTable reúne esse texto.

## Uso
Copie os arquivos para o seu projeto. Em cada sessão nova, ou depois de um `clear`, envie esta mensagem.

> Leia apenas uma vez o arquivo CORE.md. Depois vamos começar a tarefa: (descreva a tarefa).

A IA abre os arquivos de `modules/` somente quando precisar, e também uma vez. Evite deixar o arquivo referenciado em toda mensagem, porque isso traz de volta o custo que se quer evitar.

## Duas trilhas
Quem já desenvolve e quer só o necessário pode ler o `CORE.md` e escolher os módulos que servirem. A IA tende a responder de forma mais técnica e direta.

Quem está aprendendo e quer construir bons hábitos pode ler tudo, na ordem da lista abaixo, e a IA passa a explicar o motivo de cada passo.

## Arquivos
```
README.md               visão geral e uso
LICENSE                 CC BY-NC 4.0
CORE.md                 regras que valem em toda sessão
modules/
  questions.md          como perguntar e ordenar tarefas
  council.md            quatro vozes opostas e uma resposta só
  memory.md             memória pequena, gravada com aprovação
  anti-patterns.md      erros comuns de vibecoding
```

## Princípios
A economia vem da ordem do trabalho e não de pedir respostas curtas. O usuário decide e a IA sugere, pergunta e executa. A IA pode concordar quando explica o motivo. A memória só é gravada com aprovação, e o que está pendente fica sempre à vista.

## Roteiro
- [x] Etapa 0, descoberta
- [ ] Etapa 1, v0 com o núcleo e os módulos básicos
- [ ] Etapa 2, v1 com design, resumo de passagem, adaptadores por ferramenta e medição de custo
- [ ] Etapa 3, publicação e ajustes

## Licença
Conteúdo aberto sob a [CC BY-NC 4.0](LICENSE). Você pode usar, copiar e adaptar, desde que dê crédito a Terra47 e não use para fins comerciais nem venda o material ou derivados. Vale o texto completo do arquivo LICENSE.

Como a licença restringe o uso comercial, ela não cumpre a definição técnica de open source da OSI, e por isso este README fala em conteúdo aberto.

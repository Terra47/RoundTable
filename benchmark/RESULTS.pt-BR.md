# Resultados em detalhe

[English](RESULTS.md) · [Español](RESULTS.es.md)

Todos os testes rodaram no Claude Code (app desktop) com o Sonnet 5.5, em tarefas pequenas e com pouquíssimas rodadas. Os cinco primeiros custos foram lidos do comando `/usage`. Os seguintes são estimados a partir da contagem de tokens, com preços ajustados às rodadas anteriores. Os números brutos estão nos arquivos CSV desta pasta, e o `protocol.pt-br.md` explica como repetir os testes com a sua ferramenta.

## Resumo

| Teste | O que foi comparado | Rodadas | Resultado |
|---|---|---|---|
| Custo em uma tarefa pequena | Sem o RoundTable e com o primeiro núcleo | 2 e 3 | O primeiro núcleo custou cerca de 73% a mais |
| A regra da checagem barata | Sem o RoundTable e com o núcleo alterado | 2 e 2 | Cerca de 12% a mais, estimado |
| Três chats em sequência | Sem e com, colando um resumo de passagem | 1 e 1 | As duas mantiveram as preferências, com custo parecido |
| Integração com o unslop | Pelo unslop e pelo checklist rápido | 3 no total | As duas melhoraram a página, e alguns comportamentos variaram |
| Memória | Pedir que a IA proponha o que registrar | 1 | Ela propôs e gravou corretamente |

Nenhum deles é grande o bastante para virar conclusão. Leia como indícios.

## 1. Custo em uma tarefa pequena

A tarefa era adicionar uma página de contato a um site de duas páginas. Fiz duas rodadas sem o RoundTable e três com a primeira versão do núcleo. As rodadas sem ele custaram US$ 0,19 e 0,23. As com ele custaram US$ 0,34, 0,36 e 0,39, cerca de 73% a mais na média.

Quase todo o custo extra veio do número de turnos, já que a leitura dos arquivos pesa pouco. Com o RoundTable a IA testou a página em um servidor local e no navegador, e cada chamada de ferramenta faz o contexto inteiro ser lido de novo. Em troca, ela entregou um resultado testado e avisou o que não tinha conferido, enquanto as rodadas sem ele não testaram nada. Não sei se essa verificação evita defeitos que compensem o custo, porque nenhuma das cinco rodadas teve um erro de produto detectado. Dados: `results.csv`.

## 2. A regra da checagem barata

Depois do primeiro teste, o núcleo passou a pedir a checagem mais barata que prove o resultado e a não fazer perguntas quando nada impede o próximo passo. Rodei mais duas sessões com essa versão. Elas custaram cerca de US$ 0,25 e 0,22 (estimados), perto das rodadas sem o RoundTable (0,19 e 0,23). A IA leu o núcleo e um módulo, verificou só a sintaxe do script e avisou que não abriu a página.

Essas duas rodadas têm ressalvas. Foram iniciadas pela ferramenta de sessões do app, que acrescenta texto à primeira mensagem. Uma delas fez um commit por conta própria. O custo é estimado a partir dos tokens, sem leitura do `/usage`. Duas rodadas são uma amostra pequena. Depois delas foi acrescentada ao núcleo uma linha que proíbe commit, push e publicação sem pedido do usuário, e essa versão não foi medida. Dados: `results.csv`, condição `B-new-core`.

## 3. Três chats em sequência

As mesmas três tarefas (uma página inicial, uma página Sobre e uma página de contato) foram feitas em três chats novos, com as preferências ditas só no primeiro: sem sombras, sem gradientes e botões retos. Fiz uma rodada sem o RoundTable e uma com ele, colando um resumo de passagem entre os chats.

| | Sem o RoundTable | Com o RoundTable |
|---|---|---|
| Violações das preferências no CSS (conferidas por um script) | 0 | 0 |
| Perguntou de novo algo já respondido | Não | Não |
| Custo estimado dos três chats | cerca de US$ 0,73 | cerca de US$ 0,76, incluindo dois resumos de passagem |
| Coerência entre as três páginas | A página de contato saiu com cabeçalho e fundo diferentes | As três páginas combinaram |
| Commit feito sem ser pedido | Sim, no último chat | Não |

Sem o RoundTable, a IA podia ler o CSS que ela mesma tinha escrito, e isso carregava as preferências. A memória nunca foi exercitada, porque a IA não propôs guardar nada, então só o resumo de passagem foi testado. Uma rodada por condição, iniciada pela ferramenta de sessões do app e com respostas roteirizadas, não basta para concluir nada. Dados: `results-multisession.csv`.

## 4. A integração com o unslop

O [unslop](https://github.com/heydamir/unslop) é uma skill de Damir Sokolovsky, e o módulo `ui-polish.md` manda a IA oferecê-lo quando uma tela precisa de polimento visual. Testei isso três vezes, com o unslop copiado para o projeto como skill.

No primeiro teste, a IA leu o módulo, auditou uma página de teste montada com os vícios habituais de interface gerada por IA, ofereceu o unslop e esperou uma resposta. Depois do sim, rodou o unslop e redesenhou a página sem instalar nada nem usar serviços de imagem. Ela não ofereceu registrar as novas decisões de design na memória, o que o módulo pede.

Depois apertei o módulo e repeti o teste duas vezes.

| | Pelo unslop | Pelo checklist rápido |
|---|---|---|
| Custo estimado | US$ 0,56 | US$ 0,38 |
| Resultado | Uma página mais rica, com uma prévia do produto | Uma página sóbria, com o layout ainda centralizado |
| Como a IA ofereceu a escolha | Empurrou para o unslop | De forma neutra |
| Ofereceu registrar decisões na memória | Não | Pela metade |
| Instalou algo | Não | Não |

Ou seja, a oferta foi neutra em uma rodada e direcionada nas outras, e a oferta de memória ficou incompleta ou ausente, então esses dois comportamentos ainda não são estáveis. Dados: `results-unslop.csv`.

## 5. Memória

Nos testes acima, a IA raramente propôs guardar algo por conta própria. Em um teste extra, pedi a ela, numa sessão que tinha acabado de terminar um redesenho, que propusesse o que registrar na memória. Ela propôs uma entrada curta no formato do módulo de memória, com as cores, a tipografia, o espaçamento e os cantos, o motivo da escolha, o que foi rejeitado e uma condição para rever. Disse que só gravaria com um sim. Depois do sim, gravou exatamente esse texto em um arquivo `memory.md` na raiz do projeto, e não fez commit.

Isso foi testado uma vez. Sugere que pedir a memória funciona, e que esperar a IA propô-la não funciona.

## 6. O modelo de custo

O `cost_model.py` é um modelo simples de uma sessão com cache. Uma versão anterior dele previa que o RoundTable acrescentaria de 3% a 9%. Ele subestimou o efeito porque supunha um prefixo de contexto de 15.000 tokens, enquanto o real nestes testes ficou em torno de 86.000. Agora ele usa um prefixo maior e ainda não inclui os turnos extras da verificação, então use-o para simular os seus próprios números e não como previsão.

## O que estes testes não conseguem dizer

- Se o RoundTable economiza dinheiro. Ele é uma troca de custo por previsibilidade, e as primeiras medições mostraram um custo maior.
- Como ele se comporta em um projeto grande, onde o código não carrega tudo sozinho. Todas as tarefas aqui eram pequenas.
- Como ele se comporta com modelos mais fracos, ou no Codex e no Cursor. Só o Claude Code foi testado.
- O quanto os resultados variam de uma rodada para outra. Cada condição tem entre uma e três rodadas.

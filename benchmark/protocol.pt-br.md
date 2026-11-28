# Protocolo de medição

O RoundTable diz que ajuda a gastar menos contexto e a retrabalhar menos. Este protocolo existe para conferir isso com números, comparando a mesma tarefa feita com e sem ele.

## Montagem
Escolha uma tarefa pequena, bem definida e fácil de verificar, por exemplo "adicionar uma página de contato com formulário validado". Defina antes, por escrito, o critério para considerar a tarefa concluída. Prepare um repositório base em um commit fixo, que será o ponto de partida de todas as rodadas.

Mantenha iguais em todas as rodadas a ferramenta, o modelo, o repositório base e o texto do pedido inicial. A única diferença entre as duas condições é esta.

- A condição A é sem o RoundTable.
- A condição B é com o RoundTable, usando o adaptador `CLAUDE.md` (ou a mensagem de leitura única do `CORE.md`, se a sua ferramenta não tiver adaptador).

## Execução
Cada rodada começa em uma sessão nova, no mesmo commit do repositório base. Faça pelo menos três rodadas de cada condição, porque o resultado de uma IA varia de uma execução para outra, e alterne quem vai primeiro para que a ordem não pese no resultado.

Não ajude a IA além do que o pedido inicial e as respostas às perguntas dela exigirem. Se ela perguntar, responda do mesmo modo nas duas condições.

## O que anotar em cada rodada
- Tokens de entrada, de saída, de leitura e de gravação de cache, e o custo total, conforme o painel de uso da ferramenta ou do provedor (no Claude Code, o comando `/usage`).
- Quantas mensagens você precisou enviar até a tarefa ficar concluída.
- Quantas vezes a IA repetiu a mesma correção depois de ela já ter falhado.
- Quantas alterações fora do escopo ela fez, como arquivos tocados ou funcionalidades que ninguém pediu.
- Quantas vezes ela leu de novo um arquivo que já tinha lido na mesma sessão.
- Se a tarefa passou no critério definido antes.

Registre tudo em `results.csv`, uma linha por rodada.

## Custo até ficar correto
Confira você mesmo os critérios de aceite abrindo o resultado, em vez de confiar no que a IA diz. Se algum critério falhar, mande um pedido de correção e some o custo até ele passar, porque o número que importa é o custo até o trabalho ficar correto, que pode ir bem além da primeira entrega. Uma IA que entrega sem testar pode parecer mais barata e sair mais cara depois.

## Cuidados
O próprio RoundTable consome tokens quando é lido, e esse custo entra na conta da condição B sem desconto. Poucas rodadas não provam nada, então trate o resultado como indício e informe quantas rodadas foram feitas. Os números valem para aquele modelo, aquela ferramenta e aquela tarefa.

## Como relatar
Mostre a média e a variação de cada condição, junto com o modelo, a ferramenta, a data e o número de rodadas. Publique também os resultados que não mostrarem economia. Se o RoundTable não ajudar em algum caso, isso é informação útil para melhorá-lo.

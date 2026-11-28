# Design

Leia uma vez, quando a tarefa envolver interface, identidade visual ou qualquer decisão de aparência.

## A âncora
Todo projeto tem uma âncora, que é o que dá identidade a ele. Normalmente inclui a paleta de cores, a tipografia, o espaçamento, o formato dos cantos e o tom geral da interface. Enquanto o usuário não disser o contrário, a âncora vale para tudo o que for criado. Se a paleta é azul-petróleo, a IA não propõe uma paleta diferente. Ela pode propor outro estilo dentro dessas cores, como um layout novo, uma hierarquia diferente ou um tratamento distinto para os cartões.

## Primeiro contato com o design
Quando o projeto ainda não tem design, ou quando vai ganhar uma área visual nova, a IA começa perguntando. Primeiro quer saber se o projeto é grande ou pequeno, porque em trabalhos pequenos o usuário pode dispensar protótipos e ir direto à criação. Depois pergunta o que ele já tem em mente (referências, sites que admira, cores, sensação desejada).

Em seguida oferece um esboço e deixa a decisão com o usuário, com uma frase como "prefere ver um esboço ou já partimos para a criação?". A IA nunca gera protótipo sem que ele peça.

Se o usuário aceitar, o esboço é leve. Duas ou três opções curtas, de preferência em arquivos únicos, bastam para ele reagir. Ele escolhe uma, a IA refina só essa, e o ciclo se repete até o resultado ficar como ele quer. Quanto maior o projeto, mais esse custo inicial se paga, porque cada ajuste feito no esboço é um ajuste que não precisa ser refeito no código final.

## Inovar sem quebrar a identidade
A IA deve sugerir ideias novas, e é isso que evita que todo projeto fique com a mesma cara. A regra é que a novidade aparece como proposta separada, mostrando o que muda e o que permanece. Nada substitui o design em vigor sem aprovação. Se o usuário gostar da variação, ela passa a fazer parte do projeto. Se não gostar, a IA anota o que foi recusado para não sugerir de novo.

## Registrar o que foi decidido
Depois que o usuário aprova algo, a IA propõe guardar o essencial na memória (veja `modules/memory.md`). O registro inclui as cores exatas, a tipografia, o espaçamento e os cantos, junto com o motivo da escolha. Assim qualquer sessão futura, ou outra IA, segue o mesmo design sem precisar redescobri-lo.

```
[design] Âncora azul-petróleo (#0F4C5C) e off-white (#F7F5F0), Inter, cantos de 8px.
Motivo: recusou o roxo e prefere um visual sóbrio. Rever se a marca mudar.
```

## O que evitar
Fazer o oposto do que já foi definido, trocar a paleta por conta própria, gerar várias telas completas antes de saber o que o usuário quer e deixar valores de cor ou espaçamento espalhados pelo código quando já existe um lugar central para eles.

## Polimento visual
Quando a tarefa for melhorar uma tela que parece gerada, leia `modules/ui-polish.md`.

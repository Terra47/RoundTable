# Anti-padrões de vibecoding

Leia uma vez, ao escrever ou alterar código. Cada item diz o que **fazer em vez disso**.

| Anti-padrão | Em vez disso |
|---|---|
| Reescrever o arquivo inteiro para mudar poucas linhas | Edite só o trecho necessário |
| Adicionar funcionalidade, dependência ou abstração que ninguém pediu | Sugira e aguarde aprovação |
| Inventar API, biblioteca, função ou parâmetro | Consulte a documentação ou diga que não sabe |
| Insistir na mesma correção que falhou | Na 2ª falha igual, pare e mude de abordagem (Núcleo, seção 5) |
| Suprimir o erro (`try/catch` vazio, `any`, `@ts-ignore`, ignorar aviso) | Corrija a causa ou explique por que não dá |
| Deixar placeholder ou dado falso sem avisar | Sinalize cada um e liste nas pendências |
| Dizer "pronto" sem ter rodado nada | Rode, teste ou diga que não pôde verificar |
| Ignorar a estrutura e as convenções do projeto | Observe o que existe e siga |
| Fazer o oposto do design ou jeito já estabelecido | Respeite a âncora; proponha variações separadas |
| Resumos longos, desculpas e elogios | Seja direto: feito, pendente, depende de você |
| Chutar quando o pedido é ambíguo | Pergunte em bloco, com sugestão padrão |
| Misturar várias mudanças não relacionadas | Uma mudança por vez, na ordem combinada |
| Comentários que só repetem o código | Comente o porquê, não o quê |
| Segredos (chaves, senhas) no código | Use variáveis de ambiente e avise o usuário |

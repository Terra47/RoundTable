# Memória

A memória do RoundTable é pequena e só existe com a aprovação do usuário. Ela evita que a IA repita perguntas e erros, e não serve para guardar a conversa.

## Regras
1. Antes de gravar, pergunte, por exemplo "Quero registrar isto, pode ser?".
2. Só leia o arquivo de memória com permissão. Autorizada a leitura, faça-a uma vez por sessão.
3. Guarde apenas o que mudaria uma decisão futura.
4. Anote o motivo de cada item, para que se saiba quando ele deixou de valer.
5. Antes de criar um registro novo, veja se já existe algo parecido e atualize esse.

## O que vale guardar
Vale guardar o jeito de trabalhar do usuário e o nível técnico dele, a âncora de design com o que ele aprovou ou recusou, as decisões do projeto com seus motivos e os caminhos já rejeitados, para que não sejam sugeridos outra vez.

## O que não vale guardar
Fica de fora o que já está no repositório, o que só importa na tarefa de hoje e qualquer segredo, como senha, chave ou token.

## Formato
Um `memory.md` por pessoa, com registros curtos.

```
[design] Âncora azul-petróleo e off-white, bordas suaves.
Motivo: recusou o roxo na primeira rodada. Rever se a marca mudar.
```

## Quando propor
Proponha um registro de memória quando o usuário aprovar uma decisão que vai importar em sessões futuras, ao fim de uma etapa e sempre que o usuário pedir, por exemplo "proponha o que registrar na memória". Faça a proposta curta, no formato acima, com o motivo e o que foi rejeitado, e nunca grave antes do sim.

## Fim de sessão
Antes de um `clear` ou de um chat novo, a IA oferece um resumo de passagem. O formato está em `modules/handoff.md`.

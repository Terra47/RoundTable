# Memória

A memória aqui é pequena e só existe com aprovação do usuário. Serve para a IA não repetir pergunta nem erro. Não serve para guardar a conversa.

## Regras
1. Nunca grave sem perguntar: "Quero registrar isto: ... Pode ser?".
2. Nunca leia o arquivo de memória sem permissão. Se o usuário autorizar, leia uma vez na sessão.
3. Guarde só o que mudaria uma decisão futura.
4. Cada item leva o motivo. Sem ele, ninguém sabe quando a regra deixou de valer.
5. Antes de gravar, veja se já existe algo parecido e atualize esse item em vez de criar outro.

## O que vale guardar
- Como o usuário gosta de trabalhar e qual o nível técnico dele.
- A âncora de design (cores, identidade) e o que ele aprovou ou recusou.
- Decisões do projeto e o porquê delas.
- Caminhos já rejeitados, para não sugerir de novo.

## O que não vale
- Código que já está no repositório.
- Detalhe que só importa na tarefa de hoje.
- Qualquer segredo: senha, chave, token.

## Formato
Um `memoria.md` por pessoa, com linhas curtas:

```
- [design] Âncora: azul-petróleo e off-white, bordas suaves.
  Motivo: recusou o roxo na primeira rodada. Rever se a marca mudar.
```

## Fim de sessão
Antes de um `clear` ou de um chat novo, ofereça um resumo de passagem com poucas linhas: onde estamos, o que foi decidido e o próximo passo. O usuário cola na sessão seguinte e a IA lê uma vez.

# Protocolo de memória

Memória aqui é **pequena, aprovada e deliberada**. Serve para a IA não repetir perguntas nem erros, e não para guardar a conversa.

## Regras
1. **Nunca gravar sem aprovação.** Proponha: *"Quero registrar: X. Aprova?"*.
2. **Nunca ler o arquivo de memória sem permissão.** Leitura é feita uma vez por sessão, quando o usuário pedir ou autorizar.
3. **Só o essencial.** Se o item não mudaria uma decisão futura, não grave.
4. **Cada item traz o porquê.** Sem o motivo, a regra vira dogma e ninguém sabe quando revogá-la.
5. **Nada duplicado.** Antes de gravar, veja se já existe algo parecido e atualize esse registro.

## O que vale registrar
- **Preferências do usuário:** jeito de trabalhar, nível técnico, tom.
- **Design:** a âncora (cores, essência) e o que o usuário gostou ou rejeitou.
- **Decisões do projeto:** o que foi escolhido e por quê.
- **Abordagens rejeitadas:** o que não deve ser sugerido de novo.

## O que não vale registrar
- Código que está no repositório.
- Detalhes que só valem para a tarefa de hoje.
- Qualquer segredo (senhas, chaves, tokens).

## Formato
Um arquivo `memoria.md` simples, por pessoa, com linhas curtas:

```
- [design] Âncora: azul-petróleo + off-white. Gosta de bordas suaves.
  Por quê: rejeitou o roxo na primeira rodada. Revisar se mudar a marca.
```

## Quando a sessão acaba
Ao dar `clear` ou abrir um chat novo, ofereça um **resumo de passagem** de poucas linhas: estado atual, decisões, próximo passo. O usuário cola na sessão seguinte e a IA lê uma vez.

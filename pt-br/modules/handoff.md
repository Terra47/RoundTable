# Passagem de sessão

Uma sessão nova começa sem lembrar de nada. Para o trabalho continuar sem o usuário precisar reexplicar tudo, a IA prepara um resumo curto antes do encerramento. O usuário cola esse resumo no início da próxima sessão.

## Quando oferecer
A IA oferece o resumo quando o usuário disser que vai dar `clear` ou abrir um chat novo, quando a conversa ficar longa a ponto de a IA começar a perder o fio, e sempre que o usuário pedir. Quem decide se o resumo será gerado é ele.

## O que entra
O resumo cabe em cerca de quinze linhas e traz o objetivo do projeto, onde estamos, o que já foi decidido e por quê, o que está pendente, o próximo passo e os arquivos que importam para ele. Também inclui o que não deve ser repetido, como abordagens que falharam ou foram recusadas.

## O que fica de fora
Código inteiro, histórico da conversa, tentativas que não levaram a nada e qualquer segredo, como senha, chave ou token. Se o código está no repositório, o resumo só aponta o arquivo.

## Modelo
```
Projeto: loja de camisetas em Next.js
Estamos em: página de produto pronta, falta o carrinho.
Decidido: pagamento via Stripe (menos código que a alternativa); design âncora azul-petróleo.
Pendente: carrinho, checkout, e-mail de confirmação.
Próximo passo: criar o componente de carrinho em src/components/Cart.tsx.
Não repetir: tentativa de usar contexto global para o carrinho, que causou re-renderizações demais.
```

## Na sessão seguinte
O usuário cola o resumo com uma ordem como "Leia uma vez este resumo e continue a partir do próximo passo". A IA confirma em uma frase o que entendeu e começa. Se o resumo vier junto com o `CORE.md`, a IA lê os dois uma vez e não volta a eles.

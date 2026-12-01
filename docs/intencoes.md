# Intencoes

A frase passa a minusculas. A primeira regra que encaixa define a intencao.

| Intencao | Palavras | Resposta |
| --- | --- | --- |
| saldo | saldo | Le o saldo da conta de exemplo. |
| transferencia | transfer | Pede um numero. Recusa se falta, se nao e positivo, ou se passa o saldo. Nao debita. |
| cartao | cartao | Diz para bloquear e pedir outro na agencia. |
| horario | horario, agencia, balcao | Segunda a sexta, 8h as 15h, balcao de exemplo. |
| credito | emprestimo, credito | Nao aprova. |
| desconhecida | resto | Lista o que o simulador sabe fazer. |

A conta fica em `conta.py` com titular "Conta de exemplo" e saldo 2500.00 MT. Nenhuma resposta escreve nesse dicionario.

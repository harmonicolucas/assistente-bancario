"""Frases do simulador. Nao move dinheiro."""

from .intencoes import classificar
from .valor import ler_valor


def responder(conta, texto):
    intencao = classificar(texto)
    if intencao == "saldo":
        return f"O saldo disponivel da {conta['titular']} e {conta['saldo']:.2f} MT."
    if intencao == "transferencia":
        valor = ler_valor(texto.lower())
        if valor is None:
            return "Indique o valor da transferencia."
        if valor <= 0:
            return "O valor tem de ser positivo."
        if valor > conta["saldo"]:
            return "Saldo insuficiente para essa transferencia."
        restante = conta["saldo"] - valor
        return (
            f"Transferencia de {valor:.2f} MT registada apenas neste simulador. "
            f"O saldo ficaria em {restante:.2f} MT."
        )
    if intencao == "cartao":
        return (
            "Bloqueie o cartao e peca um novo na agencia. "
            "Este simulador nao liga a um banco."
        )
    if intencao == "horario":
        return "O balcao de exemplo atende de segunda a sexta, das 8h as 15h."
    if intencao == "credito":
        return "Um emprestimo depende do rendimento e das dividas. Este simulador nao aprova credito."
    return "Posso ajudar com saldo, transferencia, cartao, horario e emprestimo neste simulador."

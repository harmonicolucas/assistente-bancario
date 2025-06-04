"""Simulador de atendimento. Nao liga a um banco real."""

import re

CONTA = {"titular": "Conta de exemplo", "saldo": 2500.00}


def _valor(texto):
    encontrado = re.search(r"(\d+(?:[.,]\d{1,2})?)", texto)
    if not encontrado:
        return None
    return float(encontrado.group(1).replace(",", "."))


def responder(conta, texto):
    frase = texto.lower()
    if "saldo" in frase:
        return f"O saldo disponivel da {conta['titular']} e {conta['saldo']:.2f} MT."
    if "transfer" in frase:
        valor = _valor(frase)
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
    if "cartao" in frase or "cartão" in frase:
        return (
            "Bloqueie o cartao e peca um novo na agencia. "
            "Este simulador nao liga a um banco."
        )
    if "horario" in frase or "agencia" in frase or "agência" in frase or "balcao" in frase:
        return "O balcao de exemplo atende de segunda a sexta, das 8h as 15h."
    if "emprestimo" in frase or "empréstimo" in frase or "credito" in frase or "crédito" in frase:
        return "Um emprestimo depende do rendimento e das dividas. Este simulador nao aprova credito."
    return "Posso ajudar com saldo, transferencia, cartao, horario e emprestimo neste simulador."


if __name__ == "__main__":
    print("Assistente bancario de exemplo. Escreva sair para terminar.")
    while True:
        try:
            pergunta = input("> ")
        except EOFError:
            break
        if pergunta.strip().lower() in {"sair", "exit"}:
            break
        print(responder(CONTA, pergunta))

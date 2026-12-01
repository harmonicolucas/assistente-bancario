"""Escolhe a intencao por palavras. A primeira que encaixa ganha."""


def classificar(frase):
    texto = frase.lower()
    if "saldo" in texto:
        return "saldo"
    if "transfer" in texto:
        return "transferencia"
    if "cartao" in texto or "cartão" in texto:
        return "cartao"
    if "horario" in texto or "agencia" in texto or "agência" in texto or "balcao" in texto:
        return "horario"
    if "emprestimo" in texto or "empréstimo" in texto or "credito" in texto or "crédito" in texto:
        return "credito"
    return "desconhecida"

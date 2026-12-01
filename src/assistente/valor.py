"""Le o primeiro numero de uma frase."""

import re


def ler_valor(texto):
    encontrado = re.search(r"(\d+(?:[.,]\d{1,2})?)", texto)
    if not encontrado:
        return None
    return float(encontrado.group(1).replace(",", "."))

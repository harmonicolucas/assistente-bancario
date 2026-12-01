from .conta import CONTA
from .respostas import responder


def main():
    print("Assistente bancario de exemplo. Escreva sair para terminar.")
    while True:
        try:
            pergunta = input("> ")
        except EOFError:
            break
        if pergunta.strip().lower() in {"sair", "exit"}:
            break
        print(responder(CONTA, pergunta))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

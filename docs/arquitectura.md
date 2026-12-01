# Arquitectura

| Modulo | Papel |
| --- | --- |
| `conta.py` | O unico saldo. |
| `valor.py` | Primeiro numero da frase, com ponto ou virgula. |
| `intencoes.py` | So o nome da intencao. |
| `respostas.py` | O texto. Chama as duas pecas de cima. |
| `__main__.py` | Ciclo no terminal. |

```
PYTHONPATH=src python3 -m assistente
PYTHONPATH=src python3 tests/test_assistente.py
```

Nao ha rede, nao ha cartao real e nao ha aprovacao de credito.

# Assistente Bancario Inteligente

Intencao, leitura do valor e resposta estao em modulos separados dentro de `src/assistente`.

Responde, por regras, a saldo, transferencia, cartao, horario e emprestimo. A conta de exemplo tem 2500,00 MT. Nada disto liga a um banco.

```
PYTHONPATH=src python3 -m assistente
PYTHONPATH=src python3 tests/test_assistente.py
```

## Documentacao

- [Arquitectura](docs/arquitectura.md)
- [Intencoes](docs/intencoes.md)

Junho de 2025 a setembro de 2026.

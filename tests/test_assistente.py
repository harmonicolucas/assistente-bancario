import unittest

from assistente import CONTA, classificar, responder


class AssistenteTeste(unittest.TestCase):
    def test_saldo(self):
        self.assertEqual(classificar("qual e o saldo"), "saldo")
        self.assertIn("2500.00 MT", responder(CONTA, "qual e o saldo"))

    def test_transferencia_ok(self):
        texto = responder(CONTA, "quero transferir 100")
        self.assertIn("100.00 MT", texto)
        self.assertIn("2400.00 MT", texto)
        self.assertEqual(CONTA["saldo"], 2500.00)

    def test_transferencia_alta(self):
        self.assertIn("insuficiente", responder(CONTA, "transferir 9000").lower())

    def test_sem_valor(self):
        self.assertIn("Indique o valor", responder(CONTA, "fazer uma transferencia"))

    def test_cartao(self):
        self.assertIn("nao liga a um banco", responder(CONTA, "perdi o cartao"))

    def test_desconhecido(self):
        self.assertEqual(classificar("bom dia"), "desconhecida")
        self.assertIn("Posso ajudar", responder(CONTA, "bom dia"))


if __name__ == "__main__":
    unittest.main()

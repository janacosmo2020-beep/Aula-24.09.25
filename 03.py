from abc import ABC, abstractmethod

class Pagamento(ABC):
    def __init__(self, valor: float):
        if valor <= 0:
            raise ValueError("O valor do pagamento deve ser maior que zero.")
        self.valor = valor

        @abstractmethod
        def processar_pagamento(self):
            pass

class PagamentoPix(Pagamento):
    def processar_pagamento(self):
        print(f"Processando pagamento de R${self.valor:.2f} via Pix.")

class PagamentoDinheiro(Pagamento):
    def processar_pagamento(self):
        print(f"Processando pagamento de R${self.valor:.2f} em dinheiro.")
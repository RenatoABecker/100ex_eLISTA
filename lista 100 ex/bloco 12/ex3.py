class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        self.titular = titular
        self.__saldo = float(saldo_inicial)

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("O valor de depósito deve ser positivo.")

    def sacar(self, valor):
        if valor > self.__saldo:
            print(f"Saldo insuficiente para realizar este saque.")
        elif valor <= 0:
            print("O valor do saque deve ser maior que zero.")
        else:
            self.__saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")

    def exibir_saldo(self):
        print(f"Saldo atual da conta de {self.titular}: R$ {self.__saldo:.2f}")
        return self.__saldo

minha_conta = ContaBancaria("João", 100.0)

minha_conta.exibir_saldo()
minha_conta.depositar(50.0)
minha_conta.sacar(200.0)
minha_conta.sacar(30.0)
minha_conta.exibir_saldo()
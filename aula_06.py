class Conta:
    def __init__(self, numero):
        self.__numero = numero
        self.__saldo = 0.0

    def creditar(self, valor):
        self.__saldo += valor

    def debitar(self, valor):
        if valor <= self.__saldo:
            self.__saldo -= valor
        else:
            print("Saldo insuficiente!")

    def get_numero(self):
        return self.__numero

    def get_saldo(self):
        return self.__saldo


class Banco:
    def __init__(self):
        self.contas = [None] * 100
        self.indice = 0

    def cadastrar(self, conta: Conta):
        if self.indice < len(self.contas):
            self.contas[self.indice] = conta
            self.indice += 1
        else:
            print("Banco cheio! Não é possível cadastrar mais contas.")

    def procurar_conta(self, numero):
        for i in range(self.indice):
            if self.contas[i].get_numero() == numero:
                return self.contas[i]
        return None

    def creditar(self, numero, valor):
        conta = self.procurar_conta(numero)
        if conta:
            conta.creditar(valor)
        else:
            print("Conta não encontrada!")

    def debitar(self, numero, valor):
        conta = self.procurar_conta(numero)
        if conta:
            conta.debitar(valor)
        else:
            print("Conta não encontrada!")

    def saldo(self, numero):
        conta = self.procurar_conta(numero)
        if conta:
            print(f"Saldo da conta {numero}: R$ {conta.get_saldo():.2f}")
        else:
            print("Conta não encontrada!")

    def transferir(self, origem, destino, valor):
        conta_origem = self.procurar_conta(origem)
        conta_destino = self.procurar_conta(destino)

        if conta_origem and conta_destino:
            if conta_origem.get_saldo() >= valor:
                conta_origem.debitar(valor)
                conta_destino.creditar(valor)
                print(f"Transferência de R$ {valor:.2f} realizada com sucesso!")
            else:
                print("Saldo insuficiente para transferência!")
        else:
            print("Uma das contas não foi encontrada!")

if __name__ == "__main__":
    banco = Banco()

    conta1 = Conta("123")
    conta2 = Conta("456")

    banco.cadastrar(conta1)
    banco.cadastrar(conta2)

    banco.creditar("123", 500)
    banco.saldo("123")

    banco.transferir("123", "456", 200)
    banco.saldo("123")
    banco.saldo("456")

    banco.debitar("123", 100)
    banco.saldo("123")

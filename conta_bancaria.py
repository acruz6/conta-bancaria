import random
import datetime

class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        self.numero_conta = self._gerar_numero_conta()
        self.historico = []
        self._adicionar_transacao("Abertura da conta", saldo_inicial)
    
    def _gerar_numero_conta(self):
        """Gera um número de conta aleatório de 6 dígitos"""
        return f"{random.randint(100000, 999999)}"
    
    def _adicionar_transacao(self, descricao, valor):
        """Adiciona uma transação ao histórico"""
        data_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.historico.append({
            "data": data_hora,
            "descricao": descricao,
            "valor": valor,
            "saldo_apos": self.saldo
        })
    
    def depositar(self, valor):
        """Realiza um depósito na conta"""
        if valor <= 0:
            return False, "Valor deve ser maior que zero"
        
        self.saldo += valor
        self._adicionar_transacao("Depósito", valor)
        return True, f"Depósito de R$ {valor:.2f} realizado com sucesso"
    
    def sacar(self, valor):
        """Realiza um saque da conta"""
        if valor <= 0:
            return False, "Valor deve ser maior que zero"
        
        if valor > self.saldo:
            return False, "Saldo insuficiente"
        
        self.saldo -= valor
        self._adicionar_transacao("Saque", -valor)
        return True, f"Saque de R$ {valor:.2f} realizado com sucesso"
    
    def transferir(self, conta_destino, valor):
        """Transfere dinheiro para outra conta"""
        if valor <= 0:
            return False, "Valor deve ser maior que zero"
        
        if valor > self.saldo:
            return False, "Saldo insuficiente"
        
        # Realiza o saque da conta origem
        sucesso_saque, msg_saque = self.sacar(valor)
        if not sucesso_saque:
            return False, msg_saque
        
        # Realiza o depósito na conta destino
        sucesso_deposito, msg_deposito = conta_destino.depositar(valor)
        if not sucesso_deposito:
            # Se falhar o depósito, reverte o saque
            self.depositar(valor)
            return False, "Erro na transferência"
        
        self._adicionar_transacao(f"Transferência para {conta_destino.titular}", -valor)
        return True, f"Transferência de R$ {valor:.2f} realizada com sucesso"
    
    def verificar_saldo(self):
        """Retorna o saldo atual da conta"""
        return self.saldo
    
    def exibir_extrato(self):
        """Exibe o histórico de transações"""
        print(f"\n=== EXTRATO BANCÁRIO ===")
        print(f"Titular: {self.titular}")
        print(f"Conta: {self.numero_conta}")
        print(f"Saldo atual: R$ {self.saldo:.2f}")
        print(f"\nHistórico de transações:")
        print("-" * 50)
        
        if not self.historico:
            print("Nenhuma transação encontrada")
        else:
            for transacao in self.historico:
                valor_str = f"R$ {transacao['valor']:.2f}"
                if transacao['valor'] < 0:
                    valor_str = f"-R$ {abs(transacao['valor']):.2f}"
                print(f"{transacao['data']} | {transacao['descricao']} | {valor_str} | Saldo: R$ {transacao['saldo_apos']:.2f}")
        
        print("-" * 50)
    
    def __str__(self):
        return f"Conta {self.numero_conta} - {self.titular} - Saldo: R$ {self.saldo:.2f}"


def menu_principal():
    """Exibe o menu principal do sistema bancário"""
    print("\n" + "="*50)
    print("           SISTEMA BANCÁRIO SIMPLES")
    print("="*50)
    print("1. Criar nova conta")
    print("2. Depositar")
    print("3. Sacar")
    print("4. Transferir")
    print("5. Verificar saldo")
    print("6. Exibir extrato")
    print("7. Listar contas")
    print("0. Sair")
    print("="*50)


def main():
    """Função principal do programa"""
    contas = {}
    
    while True:
        menu_principal()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            # Criar nova conta
            titular = input("Nome do titular: ").strip()
            if not titular:
                print("Nome do titular é obrigatório!")
                continue
            
            try:
                saldo_inicial = float(input("Saldo inicial (0 para conta sem saldo): ") or "0")
                if saldo_inicial < 0:
                    print("Saldo inicial não pode ser negativo!")
                    continue
            except ValueError:
                print("Valor inválido para saldo inicial!")
                continue
            
            conta = ContaBancaria(titular, saldo_inicial)
            contas[conta.numero_conta] = conta
            print(f"\nConta criada com sucesso!")
            print(f"Número da conta: {conta.numero_conta}")
            print(f"Titular: {conta.titular}")
            print(f"Saldo inicial: R$ {conta.saldo:.2f}")
        
        elif opcao == "2":
            # Depositar
            if not contas:
                print("Nenhuma conta cadastrada!")
                continue
            
            numero_conta = input("Número da conta: ").strip()
            if numero_conta not in contas:
                print("Conta não encontrada!")
                continue
            
            try:
                valor = float(input("Valor para depositar: "))
                sucesso, mensagem = contas[numero_conta].depositar(valor)
                print(f"\n{mensagem}")
            except ValueError:
                print("Valor inválido!")
        
        elif opcao == "3":
            # Sacar
            if not contas:
                print("Nenhuma conta cadastrada!")
                continue
            
            numero_conta = input("Número da conta: ").strip()
            if numero_conta not in contas:
                print("Conta não encontrada!")
                continue
            
            try:
                valor = float(input("Valor para sacar: "))
                sucesso, mensagem = contas[numero_conta].sacar(valor)
                print(f"\n{mensagem}")
            except ValueError:
                print("Valor inválido!")
        
        elif opcao == "4":
            # Transferir
            if len(contas) < 2:
                print("É necessário pelo menos 2 contas para fazer transferência!")
                continue
            
            conta_origem = input("Número da conta origem: ").strip()
            if conta_origem not in contas:
                print("Conta origem não encontrada!")
                continue
            
            conta_destino = input("Número da conta destino: ").strip()
            if conta_destino not in contas:
                print("Conta destino não encontrada!")
                continue
            
            if conta_origem == conta_destino:
                print("Não é possível transferir para a mesma conta!")
                continue
            
            try:
                valor = float(input("Valor para transferir: "))
                sucesso, mensagem = contas[conta_origem].transferir(contas[conta_destino], valor)
                print(f"\n{mensagem}")
            except ValueError:
                print("Valor inválido!")
        
        elif opcao == "5":
            # Verificar saldo
            if not contas:
                print("Nenhuma conta cadastrada!")
                continue
            
            numero_conta = input("Número da conta: ").strip()
            if numero_conta not in contas:
                print("Conta não encontrada!")
                continue
            
            saldo = contas[numero_conta].verificar_saldo()
            print(f"\nSaldo da conta {numero_conta}: R$ {saldo:.2f}")
        
        elif opcao == "6":
            # Exibir extrato
            if not contas:
                print("Nenhuma conta cadastrada!")
                continue
            
            numero_conta = input("Número da conta: ").strip()
            if numero_conta not in contas:
                print("Conta não encontrada!")
                continue
            
            contas[numero_conta].exibir_extrato()
        
        elif opcao == "7":
            # Listar contas
            if not contas:
                print("Nenhuma conta cadastrada!")
                continue
            
            print("\n=== CONTAS CADASTRADAS ===")
            for numero, conta in contas.items():
                print(conta)
        
        elif opcao == "0":
            print("\nObrigado por usar o Sistema Bancário Simples!")
            break
        
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()

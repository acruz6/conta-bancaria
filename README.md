# Sistema Bancário Simples em Python

Um sistema bancário básico desenvolvido em Python que permite gerenciar contas bancárias com operações fundamentais.

## Funcionalidades

- ✅ **Criar conta**: Criar novas contas bancárias com titular e saldo inicial
- ✅ **Depositar**: Adicionar dinheiro à conta
- ✅ **Sacar**: Retirar dinheiro da conta (com verificação de saldo)
- ✅ **Transferir**: Transferir dinheiro entre contas
- ✅ **Verificar saldo**: Consultar o saldo atual da conta
- ✅ **Extrato**: Visualizar histórico completo de transações
- ✅ **Listar contas**: Ver todas as contas cadastradas

## Como usar

### Executar o programa
```bash
python conta_bancaria.py
```

### Menu de opções
1. **Criar nova conta**: Cria uma nova conta bancária
2. **Depositar**: Adiciona dinheiro a uma conta existente
3. **Sacar**: Remove dinheiro de uma conta (se houver saldo suficiente)
4. **Transferir**: Transfere dinheiro entre duas contas
5. **Verificar saldo**: Mostra o saldo atual de uma conta
6. **Exibir extrato**: Mostra o histórico completo de transações
7. **Listar contas**: Exibe todas as contas cadastradas
0. **Sair**: Encerra o programa

## Características do sistema

- **Números de conta únicos**: Cada conta recebe um número de 6 dígitos gerado aleatoriamente
- **Histórico de transações**: Todas as operações são registradas com data, hora e saldo resultante
- **Validações**: O sistema verifica saldo suficiente para saques e transferências
- **Interface amigável**: Menu interativo com mensagens claras
- **Tratamento de erros**: Validação de entradas e tratamento de exceções

## Exemplo de uso

```
==================================================
           SISTEMA BANCÁRIO SIMPLES
==================================================
1. Criar nova conta
2. Depositar
3. Sacar
4. Transferir
5. Verificar saldo
6. Exibir extrato
7. Listar contas
0. Sair
==================================================
Escolha uma opção: 1

Nome do titular: João Silva
Saldo inicial (0 para conta sem saldo): 1000

Conta criada com sucesso!
Número da conta: 123456
Titular: João Silva
Saldo inicial: R$ 1000.00
```

## Estrutura do código

- **Classe `ContaBancaria`**: Representa uma conta bancária individual
- **Métodos principais**:
  - `depositar(valor)`: Adiciona dinheiro à conta
  - `sacar(valor)`: Remove dinheiro da conta
  - `transferir(conta_destino, valor)`: Transfere para outra conta
  - `verificar_saldo()`: Retorna o saldo atual
  - `exibir_extrato()`: Mostra histórico de transações

## Requisitos

- Python 3.6 ou superior
- Módulos padrão do Python (não requer instalação de bibliotecas externas)

## Observações

- Este é um sistema educacional/demonstrativo
- Os dados são armazenados apenas em memória (não persistem após fechar o programa)
- Não há autenticação ou segurança avançada
- Ideal para aprendizado de programação orientada a objetos em Python

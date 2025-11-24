# teste_rapido.py
from desafio_v1 import PessoaFisica, ContaCorrente, Deposito, Saque

# Cria cliente e conta
cliente = PessoaFisica("Teste Auto", "01-01-1990", "99988877766", "Rua X, 100")
conta = ContaCorrente.nova_conta(cliente, 1, 500, 50)
cliente.contas.append(conta)

# Executa duas transações
cliente.realizar_transacao(conta, Deposito(200))
cliente.realizar_transacao(conta, Saque(50))

print("Teste automático executado. Verifique log.txt para as entradas.")

# Fim do arquivo teste_rapido.py
# Este script cria um cliente e uma conta, realiza duas transações e finaliza.
# Ele é usado para testes rápidos sem interação do usuário.
# Ele registra as transações no arquivo log.txt conforme implementado no desafio_v1.py.
# Ele não requer entrada do usuário e pode ser executado diretamente para verificar o funcionamento básico.
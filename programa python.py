# clientes.py

clientes_cadastrados = {
    '001': {
        'nome': 'João da Silva',
        'endereco': 'Rua das Flores, 123',
        'contato': '(11) 98765-4321',
        'email': 'joao.silva@email.com'
    },
    '002': {
        'nome': 'Maria Souza',
        'endereco': 'Avenida Paulista, 456',
        'contato': '(11) 91234-5678',
        'email': 'maria.souza@email.com'
    }
}

def listar_clientes():
    """Imprime a lista de clientes cadastrados."""
    print("\n--- Clientes Cadastrados ---")
    for id_cliente, dados in clientes_cadastrados.items():
        print(f"ID: {id_cliente} - Nome: {dados['nome']}")
    print("----------------------------\n")

def buscar_cliente(id_cliente):
    """Retorna os dados de um cliente pelo seu ID."""
    return clientes_cadastrados.get(id_cliente)

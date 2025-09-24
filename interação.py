# main.py
import clientes
import propostas

def calcular_valor_total(servicos):
    """Soma o valor de todos os serviços."""
    total = 0
    for servico in servicos:
        total += servico['preco']
    return total

def main():
    print("Bem-vindo ao Gerador de Orçamentos de Serviços Elétricos!")
    
    while True:
        clientes.listar_clientes()
        id_cliente = input("Digite o ID do cliente para o orçamento (ou 's' para sair): ")
        
        if id_cliente.lower() == 's':
            print("Programa encerrado.")
            break
            
        cliente = clientes.buscar_cliente(id_cliente)
        
        if not cliente:
            print("ID de cliente não encontrado. Tente novamente.")
            continue
            
        servicos = []
        while True:
            descricao = input("Descrição do serviço (ou 'p' para parar): ")
            if descricao.lower() == 'p':
                break
            
            try:
                preco = float(input("Preço do serviço (em R$): "))
                servicos.append({'descricao': descricao, 'preco': preco})
            except ValueError:
                print("Preço inválido. Digite um número.")
                
        if not servicos:
            print("Nenhum serviço adicionado. Voltando ao menu principal.")
            continue
            
        valor_total = calcular_valor_total(servicos)
        
        proposta_texto = propostas.gerar_proposta(cliente, servicos, valor_total)
        
        print("\n--- Proposta Gerada ---")
        print(proposta_texto)
        print("------------------------\n")
        
        salvar_proposta = input("Deseja salvar a proposta em um arquivo? (s/n): ")
        if salvar_proposta.lower() == 's':
            nome_arquivo = f"proposta_{cliente['nome'].replace(' ', '_')}_{id_cliente}.txt"
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                f.write(proposta_texto)
            print(f"Proposta salva como '{nome_arquivo}'")
            
        print("\nPróximo orçamento...\n")

if __name__ == "__main__":
    main()

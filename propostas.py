# propostas.py
import datetime

def gerar_proposta(cliente, servicos, valor_total):
    """Gera o texto da proposta com os detalhes do orçamento."""
    data_atual = datetime.date.today().strftime("%d/%m/%Y")
    
    proposta = f"""
        PROPOSTA DE SERVIÇOS ELÉTRICOS
        -------------------------------
        Data: {data_atual}

        Cliente:
        Nome: {cliente['nome']}
        Endereço: {cliente['endereco']}
        Contato: {cliente['contato']}
        Email: {cliente['email']}

        Serviços Propostos:
        -------------------
    """
    
    for servico in servicos:
        proposta += f"\n- {servico['descricao']} | Preço: R$ {servico['preco']:.2f}"
    
    proposta += f"""
        -------------------
        Valor Total do Orçamento: R$ {valor_total:.2f}

        Observações:
        - Esta proposta tem validade de 30 dias.
        - Os valores podem ser ajustados conforme a complexidade do projeto.
    """
    
    return proposta

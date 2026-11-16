import pandas
import numpy
import matplotlib.pyplot
import seaborn
import random
from datetime import datetime,timedelta

def gerar_dados_ficticios(num_registros=600):
    print(f"\niniciando a geração de {num_registros} registros de vendas")

    produtos = {
        'Laptop Gamer': {'categoria': 'Eletrônicos', 'preco': 7500.00},
        'Mouse Vertical': {'categoria': 'Acessórios', 'preco': 250.00},
        'Teclado Mecânico': {'categoria': 'Acessórios', 'preco': 550.00},
        'Monitor Ultrawide': {'categoria': 'Eletrônicos', 'preco': 2800.00},
        'Cadeira Gamer': {'categoria': 'Móveis', 'preco': 1200.00},
        'Headset 7.1': {'categoria': 'Acessórios', 'preco': 800.00},
        'Placa de Vídeo': {'categoria': 'Hardware', 'preco': 4500.00},
        'SSD 1TB': {'categoria': 'Hardware', 'preco': 600.00}
    }
    lista_produtos = list(produtos.keys())

    cidades_estados = {
        'São Paulo': 'SP', 'Rio de Janeiro': 'RJ', 'Belo Horizonte': 'MG',
        'Porto Alegre': 'RS', 'Salvador': 'BA', 'Curitiba': 'PR', 'Fortaleza': 'CE','Floriaópolis':'SC'
    }
    lista_cidades = list(cidades_estados.keys())

    dados_vendas=[]

    data_inicial= datetime(2026, 1, 1)
    for i in range(num_registros):
        produto_nome = random.choice(lista_produtos)

        cidade = random.choice(lista_cidades)

        quantidade = numpy.random.randint(1, 8)

        data_pedido = data_inicial + timedelta(days = int(i/5), hours = random.randint(0, 23))

        if produto_nome in ['Mouse Vertical', 'Teclado Mecânico']:
            preco_unitario = produtos[produto_nome]['preco'] * numpy.random.uniform(0.9, 1.0)
        else:
            preco_unitario = produtos[produto_nome]['preco'] 

        dados_vendas.append({
            'ID_Pedido': 1000 + i,
            'Data_Pedido': data_pedido,
            'Nome_Produto': produto_nome,
            'Categoria': produtos[produto_nome]['categoria'],
            'Preco_Unitario': round(preco_unitario, 2),
            'Quantidade': quantidade,
            'ID_Cliente': numpy.random.randint(100, 150),
            'Cidade': cidade,
            'Estado': cidades_estados[cidade]
        })
    print("Geração de dados concluída.\n")
    return pandas.DataFrame(dados_vendas)

df_vendas=gerar_dados_ficticios(500)

# print(df_vendas.head())
# print(df_vendas.info())
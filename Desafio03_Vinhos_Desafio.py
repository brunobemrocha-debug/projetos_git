""" 
Desafio 03: Análise de Dados do Mercado de Vinhos
Objetivo do Projeto

Desenvolver um fluxo completo de análise de dados, passando por:
* Limpeza e tratamento de dados
* Criação de métricas
* Análise exploratória
* Construção de dashboards interativos

Ferramentas Utilizadas
* Python (bibliotecas: pandas e numpy)
* Visual Studio Code
* Power BI
* Arquivo Excel (base de dados)

Etapas do Projeto  
  1. Tratamento de Dados (Python)  
Utilizando Python no VS Code:

Carregar a base de dados
Identificar e tratar valores nulos
Remover duplicidades
Criar novas colunas (ex: preço médio)
Garantir a qualidade dos dados
  2. Análise ExploratóriaAinda em Python:
Identificar padrões nos dados
Comparar vendas, importação e exportação
Analisar evolução ao longo dos anos
Avaliar diferenças entre tipos de vinho
  3. Preparação para BI
Exportar a base tratada para Excel
Criar tabelas agregadas, se necessário
  4. Visualização no Power BINo Power BI:
Criar um dashboard contendo, no mínimo:
Indicadores principais (KPIs)
Gráfico de vendas ao longo do tempo
Comparação entre importação e exportação
Análise por localização (estado ou país)
Filtros interativos

Perguntas que devem ser respondidas. Durante o projeto, você deverá responder:
O mercado apresenta maior volume em vendas, importação ou exportação?
O Brasil importa mais do que exporta?
Qual local possui maior valor movimentado?
Existe crescimento ao longo dos anos?
Há diferença relevante entre os tipos de vinho?

Entrega
O projeto final deve conter:
Código em Python (tratamento e análise)
Base tratada (Excel)
Dashboard no Power BI
Breve análise dos resultados encontrados

Este projeto simula uma situação real do mercado de trabalho, 
onde dados brutos precisam ser transformados em informação útil. 
Mais do que ferramentas, o foco aqui é desenvolver o 
pensamento analítico e a capacidade de gerar insights a partir dos dados.

"""

import pandas as pd

df = pd.read_excel("vinhos_desafio.xlsx")
print(df)

df = df.drop_duplicates()

df["volume_hl"] = df["volume_hl"].fillna(df["volume_hl"].median())
df["valor_usd"] = df["valor_usd"].fillna(df["valor_usd"].median())
df["preco_medio"] = df["valor_usd"] / df["volume_hl"]


df_resumo_ano_categoria = df.groupby(["ano","categoria"]).agg({
    "volume_hl": "sum", 
    "valor_usd":"sum",
    "preco_medio":"mean"
})

df.to_excel("Desafio03_Vinhos_Tratado.xlsx", index=False)
df_resumo_ano_categoria.to_excel("Desafio03_Vinhos_Resumo_Ano_Categoria.xlsx", index=False)

# print(df)
# print(df_resumo_ano_categoria)


print("df_resumo_ano_categoria")




O código está dividido em células com # %%, um recurso da extensão Jupyter do VS Code. Assim, executo o script por partes e vejo os resultados em uma aba lateral.
#%%
import pandas as pd
#%%
import numpy as np

# %%
df = pd.read_csv('vendas_nestle_estudo.csv')
# %%
df.head(5)
df.shape
df.info()
df.describe()
#%%
df.columns
#%%
#conversão em data
df['data_venda'] = pd.to_datetime(df['data_venda'])
# %%

df.sort_values('data_venda')
df['mes'] = df['data_venda'].dt.month
df['ano'] = df['data_venda'].dt.year
# %%
df['ano'].value_counts()
df['mes'].value_counts().sort_values()
# %%
df.groupby(['ano', 'mes'])['preco_produto'].sum().reset_index()
# %%
df['preco_produto'].describe()
# %%
#1. Qual foi a receita, o lucro e a quantidade vendida em cada ano?
#%%
#FATURAMENTO POR ANO 
df_faturamento_ano = df.groupby('ano')['receita_total'].sum().reset_index()
df_faturamento_ano
#%%
#LUCRO ANO
df_lucro_ano = df.groupby('ano')['lucro_total'].sum().reset_index()
df_lucro_ano

#%%
#PRODUTOS VENDIDOS POR ANO
df_qtde_ano = df.groupby('ano')['quantidade_produto'].sum().reset_index()
df_qtde_ano
#%%
print(f' A quantidade de produtos vendidos no anos de 2024 {df_qtde_ano.iloc[0, 1]:,.2f}')
print(f' A quantidade de produtos vendidos no anos de 2025 {df_qtde_ano.iloc[1, 1]:,.2f}')
print(f' A quantidade de produtos vendidos no anos de 2026 {df_qtde_ano.iloc[2, 1]:,.2f}')
print(f' A somas dos anos vendidos foi de {df_qtde_ano['quantidade_produto'].sum():.2f}')
#%%
#receita total
receita = df['receita_total'].sum()
print(f' A receita total foi de R$ {receita:,.2f}')
#%%
#2. Quais são os 10 produtos com maior receita?
df_top10_produtos = df.groupby(
    ['nome_produto'])['receita_total'].sum().sort_values(ascending=False).head(10).reset_index()
df_top10_produtos

#3. Qual categoria gera mais lucro?

lucro_categoria = df.groupby(
    ['categoria'])['lucro_total'].sum().sort_values(ascending=False).head(10).reset_index()
lucro_categoria
#4. Qual a participação de cada país na receita?

participacao_pais = df.groupby(
    ['pais'])['receita_total'].sum().sort_values(ascending=False).reset_index()
participacao_pais
#%%
#%%
#5. Qual é o ticket médio por venda?
ticket_medio = df['receita_total'].sum() / df['id_venda'].nunique()
print(f'O ticket médio por venda é de R$ {ticket_medio:,.2f}')
# %%

## Nível 2: comparações
#6. A receita cresceu de um ano para o outro? Compare sempre de 1º de janeiro a 7 de dezembro.
crescimento_ano = df.groupby('ano')['receita_total'].sum().pct_change().reset_index()
crescimento_ano
#7. Há meses com vendas mais fortes? O padrão se repete nos três anos?
meses_fortes = df.groupby(['ano', 'mes'])['receita_total'].sum().reset_index()
meses_fortes
#8. Qual canal vende mais unidades? É também o mais lucrativo?
canal_vendas = df.groupby(['canal_venda'])[['quantidade_produto', 'lucro_total']].sum().reset_index()
canal_vendas
#9. No Brasil, quais regiões e estados lideram em receita?
regiao_mais_vendas = df[df['pais'] == 'Brasil'].groupby(['regiao', 'estado'])['receita_total'].sum().sort_values(ascending=False).reset_index()
regiao_mais_vendas
#10. Quais produtos têm alta receita, mas margem baixa (lucro ÷ receita)?
produtos_margem_baixa = df.groupby(['nome_produto'])[['receita_total', 'lucro_total']].sum().reset_index()
produtos_margem_baixa['margem'] = produtos_margem_baixa['lucro_total'] / produtos_margem_baixa['receita_total']
produtos_margem_baixa = produtos_margem_baixa.sort_values(by='margem', ascending=True).head(10)
produtos_margem_baixa
# %%

### Nível 3: diagnóstico
#11. O crescimento da receita veio de preço maior ou de mais unidades vendidas?
crescimento_receita = df.groupby('ano')[['receita_total', 'quantidade_produto']].sum().reset_index()
crescimento_receita['preco_medio'] = crescimento_receita['receita_total'] / crescimento_receita['quantidade_produto']
crescimento_receita
#%%
#12. Vendas com desconto têm quantidade maior? O desconto compensa a perda de margem?
vendas_desconto = df.groupby('desconto_percentual')[['quantidade_produto', 'lucro_total']].sum().reset_index()
vendas_desconto
#13. Quantos produtos concentram 80% da receita (curva ABC)?
produtos = df.groupby(['nome_produto'])['receita_total'].sum().sort_values(ascending=False).reset_index()
produtos['receita_acumulada'] = produtos['receita_total'].cumsum()
produtos['percentual_acumulado'] = produtos['receita_acumulada'] / produtos['receita_total'].sum()
produtos_80 = produtos[produtos['percentual_acumulado'] <= 0.80]
produtos_80 
#14. A avaliação dos clientes muda conforme o produto ou o canal?
avaliacao_cliente = df.groupby(['nome_produto', 'canal_venda'])['avaliacao_cliente'].mean().reset_index()
top10_avaliacao = avaliacao_cliente.sort_values('avaliacao_cliente', ascending=False).head(10)
top10_avaliacao_ruins = avaliacao_cliente.sort_values('avaliacao_cliente', ascending=True).head(10)
top10_avaliacao
top10_avaliacao_ruins
#15. Há vendas que consumiram quase todo o estoque disponível? Em quais produtos?
vendas_estoque = df[df['quantidade_produto'] >= df['quantidade_vendida'] * 0.9]
vendas_estoque
# %%

# Análise de Vendas: produtos Nestlé (dados fictícios)

Projeto de estudo em análise de dados. Os nomes de produtos são da Nestlé, mas **todos os valores foram simulados** e não representam resultados reais da empresa.

## Contexto

Você é analista de dados júnior na área comercial. O gestor quer entender o desempenho das vendas de 2024 a 2026 e decidir onde concentrar esforços em 2027.

## Base de dados

Arquivo: `vendas_nestle_estudo.csv` (3.000 vendas, 20 colunas, de janeiro de 2024 a 7 de dezembro de 2026)

| Coluna | Descrição |
|---|---|
| id_venda | Identificador da venda |
| data_venda | Data da venda |
| id_produto, nome_produto | Código e nome do produto |
| marca_fabricante, categoria, embalagem | Características do produto |
| preco_produto, custo_produto | Preço e custo por unidade (R$) |
| quantidade_produto | Estoque disponível antes da venda |
| quantidade_vendida | Unidades vendidas |
| desconto_percentual | Desconto aplicado (%) |
| receita_total | preço × quantidade vendida × (1 - desconto) |
| lucro_total | receita - (custo × quantidade vendida) |
| canal_venda, forma_pagamento | Como a venda foi feita |
| avaliacao_cliente | Nota de 1 a 5 |
| estado, regiao, pais | Local da venda |

## Perguntas do gestor

### Nível 1: visão geral
1. Qual foi a receita, o lucro e a quantidade vendida em cada ano?
2. Quais são os 10 produtos com maior receita?
3. Qual categoria gera mais lucro?
4. Qual a participação de cada país na receita?
5. Qual é o ticket médio por venda?

### Nível 2: comparações
6. A receita cresceu de um ano para o outro? Compare sempre de 1º de janeiro a 7 de dezembro.
7. Há meses com vendas mais fortes? O padrão se repete nos três anos?
8. Qual canal vende mais unidades? É também o mais lucrativo?
9. No Brasil, quais regiões e estados lideram em receita?
10. Quais produtos têm alta receita, mas margem baixa (lucro ÷ receita)?

### Nível 3: diagnóstico
11. O crescimento da receita veio de preço maior ou de mais unidades vendidas?
12. Vendas com desconto têm quantidade maior? O desconto compensa a perda de margem?
13. Quantos produtos concentram 80% da receita (curva ABC)?
14. A avaliação dos clientes muda conforme o produto ou o canal?
15. Há vendas que consumiram quase todo o estoque disponível? Em quais produtos?

### Pergunta final
16. Se você pudesse recomendar **três ações** para 2027, quais seriam e quais números as justificam?

## Como responder cada pergunta

1. **Pergunta:** o que o gestor quer decidir?
2. **Cálculo:** quais colunas, filtros e agrupamentos usar?
3. **Resultado:** tabela ou gráfico.
4. **Conclusão:** uma ou duas frases em linguagem de negócio.
5. **Cuidado:** o que os dados não permitem afirmar?

## Ferramentas

- Python (Pandas)
- SQL
- Power BI

## Etapas

- [ 1] Carregar os dados e conferir os tipos
- [ 2] Criar as colunas de ano, mês e margem
- [ 3] Responder as perguntas dos níveis 1, 2 e 3
- [ 4] Montar o dashboard
- [ 5] Escrever as conclusões e recomendações

## Conclusões

Recomendações para 2027: (1) investir no canal mais lucrativo; (2) revisar preço ou custo dos produtos com margem baixa; (3) reforçar estoque e campanhas antes dos meses mais fortes. Os nomes e valores serão incluídos após a execução da análise.


RESPOSTAS

            Análise de vendas Nestlé (base fictícia)
1. Qual foi a receita, o lucro e a quantidade vendida em cada ano?
Cálculo: Agrupei por ano e somei receita_total, lucro_total e quantidade_produto.
Conclusão: O melhor ano foi ___, com receita de R$ ___, lucro de R$ ___ e ___ unidades.
Cuidado: Confira se todos os anos têm o mesmo número de meses e dias.
2. Quais são os 10 produtos com maior receita?
Cálculo: Agrupei por nome_produto, somei receita_total e peguei os 10 maiores.
Conclusão: O produto ___ lidera, com R$ ___.
Cuidado: Maior receita não significa maior lucro.
3. Qual categoria gera mais lucro?
Cálculo: Agrupei por categoria e somei lucro_total.
Conclusão: A categoria ___ gera mais lucro: R$ ___.
Cuidado: O total não mostra qual categoria tem a melhor margem.
4. Qual a participação de cada país na receita?
Cálculo: Somei receita_total por pais e dividi pela receita total.
Conclusão: O país ___ representa ___% da receita.
Cuidado: Participação alta não indica potencial de crescimento.
5. Qual é o ticket médio por venda?
Cálculo: Dividi a soma de receita_total pela quantidade de id_venda diferentes.
Conclusão: Cada venda gera em média R$ ___.
Cuidado: A média é afetada por vendas muito grandes.
6. A receita cresceu de um ano para o outro?
Cálculo: Somei receita_total por ano, só de 1º de janeiro a 7 de dezembro.
Conclusão: A receita variou ___% em 2025 e ___% em 2026.
Cuidado: O período não inclui o restante de dezembro.
7. Há meses com vendas mais fortes? O padrão se repete?
Cálculo: Montei uma tabela de receita_total por mes e ano.
Conclusão: Os meses mais fortes são ___, e o padrão (se repete / não se repete).
Cuidado: Três anos são pouco para garantir sazonalidade.
8. Qual canal vende mais unidades? É também o mais lucrativo?
Cálculo: Agrupei por canal_venda e somei quantidade_produto e lucro_total.
Conclusão: O canal ___ vende mais unidades e o canal ___ dá mais lucro.
Cuidado: Os dados usados não mostram o investimento necessário em cada canal.
9. No Brasil, quais regiões e estados lideram em receita?
Cálculo: Filtrei pais igual a Brasil e somei receita_total por regiao e estado.
Conclusão: A região ___ e o estado ___ lideram.
Cuidado: A comparação não considera o tamanho da população.
10. Quais produtos têm alta receita, mas margem baixa?
Cálculo: Calculei a margem (lucro_total ÷ receita_total) dos produtos com receita igual ou acima da mediana.
Conclusão: O produto ___ vende bem, mas tem margem de só ___%.
Cuidado: A margem baixa não explica a causa.
11. O crescimento veio de preço maior ou de mais unidades?
Cálculo: Comparei por ano o preço médio (receita_total ÷ quantidade_produto) e as unidades.
Conclusão: O crescimento veio principalmente de ___.
Cuidado: O preço médio também muda quando muda a mistura de produtos.
12. Vendas com desconto têm quantidade maior? Compensa?
Cálculo: Agrupei por desconto_percentual e comparei unidades médias, lucro médio e margem.
Conclusão: Com desconto, a quantidade (sobe / não sobe) e o lucro por venda (compensa / não compensa).
Cuidado: A comparação não prova que o desconto causou a diferença.
13. Quantos produtos concentram 80% da receita?
Cálculo: Ordenei os produtos por receita_total e calculei o percentual acumulado.
Conclusão: ___ de ___ produtos concentram 80% da receita.
Cuidado: Um produto fora desse grupo pode ainda ser importante para o lucro.
14. A avaliação muda conforme o produto ou o canal?
Cálculo: Calculei a média e a contagem de avaliacao_cliente por nome_produto e por canal_venda.
Conclusão: As médias vão de ___ a ___, então a diferença é (grande / pequena).
Cuidado: Grupos com poucas vendas têm médias pouco confiáveis.
15. Há vendas que consumiram quase todo o estoque? Em quais produtos?
Cálculo: Filtrei as vendas em que quantidade_produto é pelo menos 90% da coluna de estoque.
Conclusão: Houve ___ vendas assim, principalmente do produto ___.
Cuidado: Se a base não tiver coluna de estoque, não é possível responder.
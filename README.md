# RetailAnalytics | Análise de Dados e Business Intelligence

## Sobre o projeto

O RetailAnalytics é um projeto de análise de dados
voltado ao desempenho comercial de um e-commerce
internacional, utilizando dados reais de transações
para gerar insights e apoiar a tomada de decisão.

O projeto contempla desde a exploração e preparação
dos dados até a construção de um dashboard interativo
com indicadores estratégicos de negócio.

## Dashboard

![Dashboard RetailAnalytics](dashboard.png)

O dashboard permite analisar o desempenho comercial
por país e período, acompanhando indicadores de
faturamento, vendas e comportamento dos clientes.

## Tecnologias utilizadas

- Python
- Pandas
- OpenPyXL
- SQL
- SQLite
- Power BI
- Power Query
- DAX
- Git e GitHub

## Base de dados

Foi utilizado o dataset Online Retail, disponibilizado
pelo UCI Machine Learning Repository.

- 541.909 registros originais
- 8 variáveis originais
- Período: 01/12/2010 a 09/12/2011
- Moeda: libra esterlina (GBP)
- Dados reais de um e-commerce britânico

Fonte: [Online Retail - UCI](https://archive.ics.uci.edu/dataset/352/online+retail)

Referência: Chen, D. (2015). Online Retail.
UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33

Licença dos dados: CC BY 4.0.

## Metodologia

### 1. Análise exploratória (EDA)

- Identificação de valores ausentes.
- Identificação de registros duplicados.
- Verificação dos tipos de dados.
- Identificação de quantidades negativas.
- Identificação de preços não positivos.

### 2. Limpeza e transformação

- Remoção de 5.268 registros duplicados exatos.
- Tratamento de descrições ausentes.
- Separação de vendas e demais transações.
- Criação da variável Revenue.
- Exportação dos dados tratados em CSV.

Após o tratamento, foram selecionados 524.878
registros para a análise de vendas.

### 3. Análise com SQL

- Criação de banco de dados SQLite.
- Consultas de agregação.
- Contagem de valores distintos.
- Agrupamento e ordenação de dados.
- Subconsultas e CTEs.
- Cálculo de indicadores comerciais.
- Exportação dos resultados.

### 4. Business Intelligence

- Importação e transformação com Power Query.
- Desenvolvimento de medidas DAX.
- Construção de dashboard interativo.
- Segmentação por país e período.
- Validação dos indicadores entre SQL e Power BI.

## Principais indicadores (KPIs)

| Indicador | Resultado |
|---|---:|
| Faturamento bruto | £10.642.110,80 |
| Total de pedidos | 19.960 |
| Clientes identificados | 4.338 |
| Unidades vendidas | 5.572.420 |
| Ticket médio | £533,17 |
| Clientes recorrentes | 2.845 |
| Taxa de recompra | 65,58% |

## Insights e recomendações de negócio

### Desempenho temporal

Novembro de 2011 apresentou o maior faturamento,
atingindo £1.503.866,78.

Também foi identificado crescimento consecutivo
entre agosto e novembro de 2011.

**Recomendação:** avaliar padrões de demanda e
planejar estoques e campanhas comerciais para
períodos de maior movimento.

### Concentração geográfica

O Reino Unido representa 84,59% do faturamento,
evidenciando uma elevada concentração comercial.

**Recomendação:** avaliar oportunidades de expansão
internacional e diversificação de mercados.

### Desempenho dos produtos

O produto Regency Cakestand 3 Tier apresentou
o maior faturamento entre os produtos analisados,
atingindo £174.156,54.

**Recomendação:** monitorar a disponibilidade,
a demanda e a rentabilidade dos principais produtos.

### Recorrência dos clientes

Dos 4.338 clientes identificados, 2.845 realizaram
mais de uma compra, resultando em uma taxa de
recompra de 65,58%.

**Recomendação:** avaliar estratégias de fidelização,
segmentação de clientes e campanhas de recompra.

## Premissas e limitações

- Dezembro de 2011 contém dados somente até o dia 9.
- O faturamento analisado é bruto, sem descontar
  devoluções e cancelamentos.
- Registros sem identificação do cliente foram
  preservados nas análises comerciais, mas excluídos
  dos indicadores de clientes.
- Códigos iniciados por números foram utilizados
  como critério aproximado de identificação de produtos.
- Registros duplicados exatos foram considerados
  redundantes para fins desta análise.
- A base não apresenta informações suficientes
  para calcular lucro ou margem de contribuição.
- Os resultados são históricos e descritivos,
  não representando previsões ou relações causais.

## Estrutura do projeto

```text
RetailAnalytics/
├── data/
├── results/
│   ├── kpis.csv
│   ├── monthly.csv
│   ├── countries.csv
│   ├── products.csv
│   └── customers.csv
├── .gitignore
├── dashboard.png
├── exploratory_analysis.py
├── data_cleaning.py
├── database.py
├── sql_analysis.py
├── requirements.txt
├── RetailAnalytics.pbix
└── README.md
```

## Como executar o projeto

### 1. Preparar a base de dados

Baixe o dataset Online Retail na fonte oficial
e coloque o arquivo na pasta:

```text
data/Online Retail.xlsx
```

Crie a pasta data, caso ela não exista.

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Executar as análises

```bash
python exploratory_analysis.py
python data_cleaning.py
python database.py
python sql_analysis.py
```

### 6. Visualizar o dashboard

Abra o arquivo RetailAnalytics.pbix no Power BI Desktop.

Para atualizar a base, ajuste o caminho do arquivo
sales_cleaned.csv nas configurações da fonte de dados
do Power Query.

## Competências demonstradas

- Análise exploratória de dados (EDA).
- Limpeza e transformação de dados.
- Consultas e análises com SQL.
- Construção de indicadores de negócio.
- Visualização de dados e Business Intelligence.
- Desenvolvimento de dashboards interativos.
- Validação e consistência de indicadores.
- Interpretação de resultados.
- Tomada de decisão orientada por dados.

## Autor

Edinei Silva de Campos Filho

Projeto de portfólio em Análise de Dados e
Business Intelligence.
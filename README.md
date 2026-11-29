# 🐍 Python & Análise de Dados — Roadmap de Estudos

Repositório dedicado ao meu aprendizado em Python, SQL e análise de dados. Aqui organizo exercícios, registro minha evolução e planejo projetos práticos para transformar os conhecimentos estudados em soluções reais.

Meu objetivo é construir uma base sólida em programação e bancos de dados, direcionando minha formação principalmente para **Análise de Dados e Business Intelligence**, sem deixar de explorar automação e Engenharia de Dados como possibilidades futuras.

## 🎯 Direcionamento

- **Foco principal:** Análise de Dados e Business Intelligence.
- **Base técnica:** Python, SQL, bancos de dados, Excel e estatística.
- **Complementos:** automação, integração de dados e desenvolvimento web básico.
- **Possibilidades futuras:** Engenharia de Dados e, mais adiante, Ciência de Dados.

Sou estudante de Análise e Desenvolvimento de Sistemas (ADS) e estagiário na área de TI. Tenho contato acadêmico com programação, desenvolvimento web e bancos de dados, e utilizo este repositório para documentar minha evolução.

**Inglês:** nível B2. Pretendo continuar desenvolvendo o idioma por meio da leitura de documentação, cursos e materiais técnicos.

## 🗺️ Roadmap de Estudos

O roadmap é dividido por etapas. As caixas são marcadas conforme os conhecimentos são praticados e aplicados — não apenas quando um curso ou uma aula é concluído.

## 🟢 Fase 0: Fundamentos de Programação

### Curso em Vídeo — Mundos 1, 2 e 3

- [x] Mundo 1: tipos primitivos, operadores, módulos e estruturas condicionais.
- [x] Mundo 2: estruturas condicionais e laços de repetição.
- [x] Mundo 3: tuplas, listas, dicionários e funções.
- [x] Modularização, pacotes e tratamento de erros e exceções.

### Consolidação prática

- [x] [Lista 0 — Exercícios da Faculdade](./lista_00_faculdade/): coletânea complementar de 139 exercícios acadêmicos, distribuídos em 11 listas, abrangendo lógica de programação, estruturas condicionais, repetição, vetores, matrizes, tuplas, dicionários e funções. Destinada à pratica e consolidação dos fundamentos de Python.
- [x] Lista 1: exercícios básicos de lógica.
- [x] Lista 2: desafios práticos combinando os fundamentos.
- [x] Lista 3: funções, parâmetros, retornos, `*args`, `**kwargs` e documentação.
- [x] Projeto de console: Gerenciador de Despesas.
- [x] Fundamentos de Git e GitHub.
- [x] Ambientes virtuais com `venv` e gerenciamento de pacotes com `pip`.


## 🟡 Fase 1: Python Aplicado a Dados & SQL Básico

### Python

- [ ] Manipulação de arquivos `.txt`, `.csv` e `.json`.
- [ ] Módulos `csv` e `json`.
- [ ] Organização de caminhos e arquivos com `pathlib`.
- [ ] Manipulação de datas com `datetime`.
- [ ] Compreensões de listas (*list comprehensions*).
- [ ] Jupyter Notebook: ambiente para explorar dados, executar análises e registrar conclusões.
- [ ] Manter a prática de Python em paralelo aos estudos de SQL.

### SQL — revisão e fundamentos

- [ ] Revisar `SELECT`, `WHERE`, `ORDER BY` e `DISTINCT`.
- [ ] Funções de agregação: `COUNT`, `SUM`, `AVG`, `MIN` e `MAX`.
- [ ] `GROUP BY` e `HAVING`.
- [ ] Relacionamentos entre tabelas e chaves primárias e estrangeiras.
- [ ] `INNER JOIN` e `LEFT JOIN`.

### Projeto

- [ ] **Gerenciador de Despesas V2:** salvar e recuperar registros utilizando JSON e, posteriormente, SQLite.

## 🟠 Fase 2: Banco de Dados, Excel & Introdução ao BI

### SQL — intermediário e avançado

- [ ] Subconsultas (*subqueries*).
- [ ] `CASE WHEN`.
- [ ] CTEs com `WITH`.
- [ ] Funções de data e texto.
- [ ] Funções de janela (*window functions*): `ROW_NUMBER`, `RANK`, `LAG` e agregações com `OVER`.
- [ ] Criação e alteração de tabelas (DDL), restrições e relacionamentos.
- [ ] Normalização e fundamentos de modelagem de dados.
- [ ] Noções de índices e desempenho de consultas.

### Bancos de dados

- [ ] Aprofundar o uso de MySQL, aproveitando o contato prévio com MySQL Workbench.
- [ ] Utilizar SQLite para praticar a integração entre Python e SQL com `sqlite3`.
- [ ] Conhecer PostgreSQL posteriormente, conforme a necessidade dos projetos ou das vagas de interesse.

### Excel

- [ ] Revisar fundamentos e funções essenciais.
- [ ] Funções condicionais e de busca: `SE`, `SOMASES`, `CONT.SES`, `PROCV` e `PROCX`.
- [ ] Tabelas dinâmicas.
- [ ] Gráficos, indicadores e organização de relatórios.
- [ ] Power Query: importação, transformação e limpeza de dados.

### Power BI — fundamentos

- [ ] Conhecer a interface e importar fontes de dados.
- [ ] Transformar dados com Power Query.
- [ ] Criar relacionamentos básicos entre tabelas.
- [ ] Criar medidas iniciais com DAX.
- [ ] Desenvolver um primeiro dashboard simples.

### Projeto

- [ ] **Banco de Dados de Suporte de TI:** modelar um cenário fictício de chamados, usuários, equipamentos e categorias; desenvolver consultas para analisar indicadores. Utilizar dados sintéticos, sem informações internas da empresa onde trabalho.

## 🔵 Fase 3: Análise de Dados com Python

### Estatística

- [ ] Estatística descritiva.
- [ ] Média, mediana e moda.
- [ ] Variância e desvio padrão.
- [ ] Distribuições e identificação de valores atípicos (*outliers*).
- [ ] Correlação, amostragem e interpretação de resultados.

### Bibliotecas Python

- [ ] NumPy: arrays e operações matemáticas fundamentais.
- [ ] Pandas: Series e DataFrames.
- [ ] Leitura e manipulação de arquivos CSV, Excel e JSON.
- [ ] Limpeza de dados: valores ausentes, duplicatas, tipos e datas.
- [ ] Seleção, filtragem, ordenação, agrupamentos e agregações.
- [ ] Combinação de tabelas com `merge()` e `concat()`.
- [ ] Visualização com Matplotlib e introdução ao Seaborn.

### Projeto

- [ ] **Análise Exploratória de Dados (EDA):** investigar uma base pública brasileira, formular perguntas, tratar os dados e apresentar conclusões.
- [ ] **Análise de Preços de Combustíveis:** utilizar dados públicos da ANP para investigar variações por período, estado e município.

## 🟣 Fase 4: Business Intelligence & Comunicação de Resultados

### Power BI — aprofundamento

- [ ] Preparação e transformação de dados com Power Query.
- [ ] Modelagem de dados e relacionamentos.
- [ ] Noções de modelo dimensional, incluindo tabelas fato e dimensão (esquema estrela).
- [ ] DAX: medidas, contexto de filtro e funções como `CALCULATE`, `DIVIDE` e `DISTINCTCOUNT`.
- [ ] Indicadores (KPIs), filtros e dashboards interativos.
- [ ] Escolha de gráficos adequados e apresentação de resultados.
- [ ] Storytelling com dados: explicar o que os dados mostram e quais decisões podem ser consideradas.

### Projeto

- [ ] **Dashboard de Análise de Combustíveis:** transformar a análise realizada com Python em um painel interativo no Power BI, utilizando a mesma fonte de dados.

## 🔴 Fase 5: Integração, Automação & Fundamentos de Engenharia de Dados

- [ ] Consumo de APIs REST com `requests`.
- [ ] Tratamento de respostas JSON.
- [ ] Integração entre Python e bancos de dados.
- [ ] Conceitos de ETL (Extract, Transform, Load).
- [ ] Automação e agendamento de tarefas.
- [ ] SQLAlchemy para integração com bancos quando fizer sentido para os projetos.
- [ ] Testes automatizados com `pytest`.
- [ ] Programação Orientada a Objetos (POO) aplicada à organização de projetos.
- [ ] Organização e execução de pipelines de dados.

### Projeto

- [ ] **Pipeline de Dados:** consumir dados de uma API pública, tratar as informações com Python e carregá-las em um banco de dados para consulta e análise.

## ⚫ Fase 6: Especialização

### 📊 Análise de Dados & Business Intelligence — foco principal

- [ ] Estatística aplicada e interpretação de dados.
- [ ] SQL e análise de indicadores de negócio.
- [ ] Storytelling e comunicação de resultados.
- [ ] Power BI e visualização avançada.
- [ ] Projetos completos de análise de dados.

### 🗄️ Engenharia de Dados — possibilidade futura

- [ ] Modelagem dimensional e Data Warehousing.
- [ ] Docker.
- [ ] Apache Airflow.
- [ ] dbt.
- [ ] Computação em nuvem: AWS, Azure ou GCP.
- [ ] PySpark.

### 🤖 Ciência de Dados — possibilidade futura

- [ ] Estatística avançada e probabilidade.
- [ ] Fundamentos de Machine Learning.
- [ ] Scikit-learn.
- [ ] Modelagem e avaliação preditiva.

## 💼 Projetos e Portfólio

Pretendo adicionar aqui os projetos desenvolvidos ao longo dos estudos, com links para seus respectivos repositórios. A ideia é apresentar não apenas as tecnologias utilizadas, mas também o problema investigado, o processo e os resultados obtidos.

| Projeto | Descrição | Repositório |
|---|---|---|
| Gerenciador de Despesas V2 | Evolução do projeto de console, com persistência em arquivos e banco de dados. | A adicionar |
| Banco de Dados de Suporte de TI | Modelagem relacional e consultas SQL com dados sintéticos. | A adicionar |
| Análise de Preços de Combustíveis | Análise exploratória de dados públicos da ANP com Python e Pandas. | A adicionar |
| Dashboard de Combustíveis | Visualização dos resultados da análise utilizando Power BI. | A adicionar |
| Pipeline de Dados | Integração de API, Python e banco de dados. | A adicionar |

> Os links serão adicionados conforme os projetos forem desenvolvidos e publicados.

## 📚 Estratégia de Estudos

- Priorizar SQL e praticar consultas regularmente.
- Manter Python em prática, aplicando-o aos assuntos estudados e aos projetos.
- Revisar Excel a partir de exercícios práticos, concentrando os estudos nas lacunas identificadas.
- Aprender Power BI gradualmente, começando pela preparação dos dados e pelos dashboards básicos.
- Utilizar documentação, cursos e materiais em inglês para manter e desenvolver o inglês técnico.
- Registrar nos READMEs dos projetos a pergunta investigada, a origem dos dados, o método utilizado, os resultados e as conclusões.
- Marcar uma etapa como concluída quando conseguir aplicar o conhecimento de forma independente, e não apenas após assistir às aulas.

## 📝 Observações

Este roadmap é um planejamento em evolução, não uma lista rígida de tecnologias que precisam ser dominadas. Os conteúdos poderão ser reorganizados conforme minha experiência, meus projetos, a graduação e as oportunidades profissionais.

A prioridade atual é construir uma base consistente em **SQL, Python aplicado a dados, Excel e Power BI**, mantendo Desenvolvimento Web como conhecimento complementar e explorando Engenharia de Dados conforme a evolução dos estudos.

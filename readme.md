# AWS Glue Job: Estudo de Transformação com PySpark

Este repositório contém um script de estudo para **AWS Glue ETL**, focado na manipulação de DataFrames utilizando PySpark e a criação de lógica personalizada via UDFs (User Defined Functions).

## 🚀 Objetivo

O script simula um job de ETL que:

1. Inicializa um contexto Spark e Glue.
2. Cria um DataFrame de exemplo em memória.
3. Aplica uma lógica de categorização de idade utilizando `match/case` (Python 3.10+).
4. Exibe os resultados no console para validação de esquema e dados.

## 🛠️ Tecnologias Utilizadas

* **Python**: Linguagem base para o script.
* **PySpark**: Engine de processamento distribuído.
* **AWS Glue Library**: Extensões da AWS para gerenciamento de jobs e contextos de ETL.
* **Ubuntu/WSL**: O ambiente de desenvolvimento sugerido para testes locais de scripts Python.

## 📋 Estrutura do Código

### 1. Categorização de Idade

A função `categorizar_idade` utiliza a estrutura de *pattern matching* para segmentar os registros:

| Faixa Etária | Categoria |
| :--- | :--- |
| `None` | Desconhecido |
| < 12 | Criança |
| 12 - 17 | Adolescente |
| 18 - 59 | Adulto |
| >= 60 | Idoso |

### 2. Fluxo Principal (`main`)

* **Inicialização**: Configura o `GlueContext` e `SparkSession`.
* **Transformação**: Registra a UDF e adiciona a nova coluna `categoria` ao DataFrame original.
* **Commit**: Finaliza o job, essencial para sinalizar o término com sucesso no console da AWS.

## ⚙️ Como Executar

### Opção 1: Usando Docker Compose

Este projeto já traz um `docker-compose.yml` para subir um container com o ambiente AWS Glue / PySpark.

1. Confirme que as variáveis de ambiente necessárias estão definidas ou use um arquivo `.env` com:
   * `HOME` = caminho do seu diretório home
   * `WORKSPACE_LOCATION` = caminho até o diretório `scripts`
   * `PROFILE_NAME` = nome do profile aws

2. Suba o container:

   ```bash
   docker compose up -d
   ```

3. Abra um shell no container:

   ```bash
   docker compose exec glue_pyspark bash
   ```

4. Execute o job dentro do container:

   ```bash
   python /home/hadoop/workspace/src/job.py --JOB_NAME "meu-estudo-glue"
   ```

> O volume do projeto é montado em `/home/hadoop/workspace/`, então o script `job.py` fica disponível nesse caminho.

### Opção 2: Usando VS Code com Dev Containers

Se você usar o VS Code com um Dev Container, pode trabalhar no mesmo ambiente isolado e ligado ao Docker:

1. Abra o repositório no VS Code.
2. Configure ou use a extensão `Remote - Containers` / `Dev Containers`.
3. Crie um container usando o `docker-compose.yml` existente ou um arquivo de definição de Dev Container que aponte para o serviço `glue_pyspark`.
4. Dentro do Dev Container, execute:

   ```bash
   python /home/hadoop/workspace/src/job.py --JOB_NAME "meu-estudo-glue"
   ```

### Opção 3: Execução local rápida

Se preferir testar sem Docker, basta ter um ambiente Python e Spark compatível instalado:

```bash
python job.py --JOB_NAME "meu-estudo-glue"
```

## 📊 Exemplo de Saída

Ao executar o script, o DataFrame transformado terá a seguinte estrutura:

```text
+---+--------+-----+-----------+
| id|    nome|idade|  categoria|
+---+--------+-----+-----------+
|  1|     Ana|   25|     Adulto|
|  2|   Bruno|   68|      Idoso|
|...|     ...|  ...|        ...|
+---+--------+-----+-----------+
```

---

> **Nota de Estudo**: Como o projeto utiliza Spark SQL e UDFs, uma evolução natural seria explorar o uso de `when/otherwise` do `pyspark.sql.functions` para performance superior em grandes volumes de dados, evitando a serialização de funções Python.

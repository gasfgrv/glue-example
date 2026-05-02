import pytest
from pyspark.sql import SparkSession

from scripts.src.job import categorizar_idade, criar_dataframe_exemplo, transformar_dataframe


@pytest.fixture(scope="session")
def spark_session():
    """Cria uma sessão do Spark para uso durante os testes."""
    spark = SparkSession.builder.master(
        "local[*]").appName("GlueJobTest").getOrCreate()
    yield spark
    spark.stop()


def test_categorizar_idade():
    """Testa a lógica da função categorizar_idade para diferentes faixas etárias."""
    assert categorizar_idade(None) == "Desconhecido"
    assert categorizar_idade(5) == "Criança"
    assert categorizar_idade(11) == "Criança"
    assert categorizar_idade(12) == "Adolescente"
    assert categorizar_idade(17) == "Adolescente"
    assert categorizar_idade(18) == "Adulto"
    assert categorizar_idade(30) == "Adulto"
    assert categorizar_idade(59) == "Adulto"
    assert categorizar_idade(60) == "Idoso"
    assert categorizar_idade(70) == "Idoso"
    assert categorizar_idade(100) == "Idoso"


def test_criar_dataframe_exemplo(spark_session):
    """Testa a criação do DataFrame e valida se as colunas estão corretas."""
    df = criar_dataframe_exemplo(spark_session)

    assert df.count() == 6
    assert set(df.columns) == {"id", "nome", "idade"}


def test_transformar_dataframe(spark_session):
    """Testa a transformação do DataFrame e valida se a nova coluna 'categoria' está correta."""
    df = criar_dataframe_exemplo(spark_session)
    df_transformado = transformar_dataframe(df, spark_session)

    assert "categoria" in df_transformado.columns

    categorias_esperadas = {
        25: "Adulto",
        68: "Idoso",
        17: "Adolescente",
        45: "Adulto",
        12: "Adolescente",
        33: "Adulto"
    }

    for row in df_transformado.collect():
        idade = row["idade"]
        categoria = row["categoria"]
        assert categoria == categorias_esperadas[idade]

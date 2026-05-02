import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions, GlueArgumentError
from pyspark import SparkContext
from pyspark.sql.functions import udf, col
from pyspark.sql.types import StringType


def categorizar_idade(idade):
    match idade:
        case None:
            return "Desconhecido"
        case n if n < 12:
            return "Criança"
        case n if n < 18:
            return "Adolescente"
        case n if n < 60:
            return "Adulto"
        case _:
            return "Idoso"


def criar_dataframe_exemplo(spark):
    dados = [
        (1, "Ana", 25),
        (2, "Bruno", 68),
        (3, "Carlos", 17),
        (4, "Diana", 45),
        (5, "Eduardo", 12),
        (6, "Fernanda", 33),
    ]

    colunas = ["id", "nome", "idade"]
    return spark.createDataFrame(dados, colunas)


def transformar_dataframe(df, spark):
    categorizar_udf = udf(categorizar_idade, StringType())
    spark.udf.register("categorizar_idade", categorizar_udf)

    return df.withColumn(
        "categoria",
        categorizar_udf(col("idade"))
    )


def main():
    try:
        args = getResolvedOptions(sys.argv, ["JOB_NAME"])
    except GlueArgumentError:
        args = {"JOB_NAME": "local_glue_job"}

    sc = SparkContext()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    df = criar_dataframe_exemplo(spark)

    print("DataFrame original:")
    df.show()
    df.printSchema()

    df_transformado = transformar_dataframe(df, spark)

    print("DataFrame transformado:")
    df_transformado.show()
    df_transformado.printSchema()

    job.commit()


if __name__ == "__main__":
    main()

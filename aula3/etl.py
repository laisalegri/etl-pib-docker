import os
import boto3
import pandas as pd

UF = os.getenv("UF", "SC")
BUCKET = os.getenv("BUCKET", "secretaria-sc-dados")

# Extrair
df = pd.read_csv("dados/pib_municipios.csv")

# Transformar
df_uf = df[df["uf"] == UF]
df_uf.to_parquet(f"dados/pib_{UF}.parquet", index=False)

# Carregar: envia para a camada processed do bucket
s3 = boto3.client("s3")
s3.upload_file(f"dados/pib_{UF}.parquet", BUCKET, f"processed/pib_{UF}.parquet")
print(len(df_uf), "linhas enviadas para", BUCKET)

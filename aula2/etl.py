import os
import pandas as pd

UF = os.getenv("UF", "SC")

# Extrair
df = pd.read_csv("dados/pib_municipios.csv")

# Transformar
df_uf = df[df["uf"] == UF]

# Carregar
df_uf.to_parquet(f"dados/pib_{UF}.parquet", index=False)
print(len(df_uf), "linhas gravadas em", f"dados/pib_{UF}.parquet")

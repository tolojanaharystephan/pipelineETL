import pandas as pd
from sqlalchemy import create_engine

# Connexion PostgreSQL
engine = create_engine("postgresql://postgres:postgres@localhost:5432/data_engineering")

# Supposons df a 1 million de lignes
df = pd.read_csv("gros_fichier.csv")

# Transformation minimale
df["age_double"] = df["age"] * 2
df["classe"] = df["age"].apply(lambda x: "Vieux" if x >= 50 else "Jeune")

# Insertion par batch
chunksize = 10000  # 10 000 lignes à la fois
df.to_sql("personnes", engine, if_exists="append", index=False, chunksize=chunksize)
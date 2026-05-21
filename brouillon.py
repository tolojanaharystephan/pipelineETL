import pandas as pd
from sqlalchemy import create_engine

# Connexion PostgreSQL
engine = create_engine("postgresql://postgres:postgres@localhost:5432/data_engineering")

# Ingestion
df_db = pd.read_sql("SELECT * FROM personnes", engine)

# Verification
if df_db.empty:
    print("aucune données trouvées")
    exit()

# Suppression des doublons
df = df_db.drop_duplicates().reset_index(drop=True)

# Filtrage
df = df[df["age"] >= 18].copy()

# Transformation
df["age_double"] = df["age"] * 2
df["classe"] = df["age"].apply(lambda x: "Vieux" if x >= 50 else "Jeune")

# Insertion dans PostgreSQL
df.to_sql("personnes", engine, if_exists="append", index=False)

# Affichage
print(df)
print(f"{len(df)} lignes insérées")

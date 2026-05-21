import pandas as pd
from sqlalchemy import create_engine

# Connexion PostgreSQL
engine = create_engine("postgresql://postgres:postgres@localhost:5432/data_engineering")

# Ingestion
df = pd.read_sql("SELECT * FROM personnes", engine)

# Vérification
if df.empty:
    print("Aucune donnée trouvée")
    exit()

# Nettoyage et transformation
df = (
    df.drop_duplicates()
      .query("age >= 18")
      .assign(
          age_double = lambda x: x["age"] * 2,
          classe = lambda x: x["age"].apply(lambda y: "Vieux" if y >= 50 else "Jeune")
      )
      .reset_index(drop=True)
)

# Insertion dans PostgreSQL (remplacer la table)
df.to_sql("personnes", engine, if_exists="replace", index=False)

# Affichage
print(df)
print(f"{len(df)} lignes insérées")
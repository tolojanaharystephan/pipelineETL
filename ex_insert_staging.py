import pandas as pd
from sqlalchemy import create_engine, text

# Connexion PostgreSQL
engine = create_engine("postgresql://postgres:postgres@localhost:5432/data_engineering")

# 1️⃣ Ingestion depuis CSV
file_path = r"C:\Users\Tolojanahary\Documents\donnee.csv"
df = pd.read_csv(file_path)

# 2️⃣ Vérification des données
if df.empty:
    print("aucune données trouvées")
    exit()

# 3️⃣ Suppression des doublons (basé sur toutes les colonnes)
df = df.drop_duplicates().reset_index(drop=True)

# 4️⃣ Transformation
df = df[df["age"] >= 18].copy()
df["age_double"] = df["age"] * 2
df["classe"] = df["age"].apply(lambda x: "Vieux" if x >= 50 else "Jeune")

# 5️⃣ Créer une table temporaire "staging" pour éviter les doublons
with engine.begin() as conn:
    # Supprime la table staging si elle existe
    conn.execute(text("DROP TABLE IF EXISTS staging"))
    
    # Crée la table staging
    df.head(0).to_sql("staging", conn, if_exists="replace", index=False)
    
    # Insère les données dans staging
    df.to_sql("staging", conn, if_exists="append", index=False)
    
    # 6️⃣ Insérer dans "personnes" en évitant les doublons
    # Supposons que "nom" + "age" définissent l'unicité (à adapter selon ton cas)
    insert_sql = """
    INSERT INTO personnes (nom, age, age_double, classe)
    SELECT nom, age, age_double, classe
    FROM staging
    ON CONFLICT (nom, age) DO NOTHING;
    """
    conn.execute(text(insert_sql))

print(f"{len(df)} lignes préparées et insérées si nouvelles")
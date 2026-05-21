from sqlalchemy import text, create_engine

# Connexion PostgreSQL
engine = create_engine("postgresql://postgres:postgres@localhost:5432/data_engineering")

with engine.begin() as conn:
    copy_sql = """
    COPY personnes(nom, age, age_double, classe)
    FROM 'C:/Users/Tolojanahary/Desktop/Data/temp.csv'
    DELIMITER ','
    CSV HEADER;
    """
    conn.execute(text(copy_sql))
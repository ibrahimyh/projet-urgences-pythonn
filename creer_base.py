from database.database import create_db_and_tables
from repositories.donnees_initiales import initialiser_priorites

create_db_and_tables()
initialiser_priorites()
print("Base créée.")
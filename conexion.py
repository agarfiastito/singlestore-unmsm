"""Practica: conectar Python a SingleStore y subir el codigo a GitHub."""
import os

import singlestoredb as s2
from dotenv import load_dotenv

load_dotenv()  # lee las credenciales del archivo .env


def conectar():
    return s2.connect(
        host=os.getenv("S2_HOST"),
        port=int(os.getenv("S2_PORT", "3306")),
        user=os.getenv("S2_USER"),
        password=os.getenv("S2_PASSWORD"),
        database=os.getenv("S2_DATABASE"),
    )


def main():
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS alumnos (
                    id INT PRIMARY KEY,
                    nombre VARCHAR(100),
                    carrera VARCHAR(100)
                )
            """)
            cur.execute("""
                REPLACE INTO alumnos VALUES
                    (1, 'Antonio', 'Ingenieria de Sistemas'),
                    (2, 'Maria', 'Ingenieria de Software'),
                    (3, 'Luis', 'Ciencia de la Computacion')
            """)
            conn.commit()

            cur.execute("SELECT id, nombre, carrera FROM alumnos ORDER BY id")
            print("Alumnos en db_unmsm:")
            for fila in cur.fetchall():
                print(" ", fila)


if __name__ == "__main__":
    main()

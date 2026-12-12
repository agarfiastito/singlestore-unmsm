"""Pobla la tabla alumnos con 1 millon de registros aleatorios."""
import random
import time

from conexion import conectar

TOTAL = 1_000_000
LOTE = 10_000

NOMBRES = [
    "Antonio", "Maria", "Luis", "Ana", "Carlos", "Lucia", "Jorge", "Sofia",
    "Pedro", "Valeria", "Miguel", "Camila", "Jose", "Fernanda", "Diego",
    "Gabriela", "Ricardo", "Daniela", "Andres", "Paola",
]
APELLIDOS = [
    "Garcia", "Rodriguez", "Lopez", "Martinez", "Gonzalez", "Perez",
    "Sanchez", "Ramirez", "Torres", "Flores", "Rivera", "Quispe",
    "Mamani", "Huaman", "Chavez", "Vargas", "Rojas", "Castillo",
]
CARRERAS = [
    "Ingenieria de Sistemas", "Ingenieria de Software",
    "Ciencia de la Computacion", "Ingenieria Industrial",
    "Estadistica", "Matematica", "Economia", "Administracion",
]


def generar_lote(inicio, fin):
    return [
        (
            i,
            f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)}",
            random.choice(CARRERAS),
        )
        for i in range(inicio, fin)
    ]


def main():
    t0 = time.time()
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS alumnos (
                    id INT PRIMARY KEY,
                    nombre VARCHAR(100),
                    carrera VARCHAR(100)
                )
            """)
            sql = "REPLACE INTO alumnos (id, nombre, carrera) VALUES (%s, %s, %s)"

            for inicio in range(1, TOTAL + 1, LOTE):
                fin = min(inicio + LOTE, TOTAL + 1)
                cur.executemany(sql, generar_lote(inicio, fin))
                conn.commit()
                print(f"Insertados {fin - 1:,} / {TOTAL:,}  ({time.time() - t0:.1f}s)")

            cur.execute("SELECT COUNT(*) FROM alumnos")
            print(f"\nTotal de filas en alumnos: {cur.fetchone()[0]:,}")
            print(f"Tiempo total: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

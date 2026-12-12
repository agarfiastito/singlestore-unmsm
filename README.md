# singlestore-unmsm

Práctica de Big Data (clase 14): conectar Python a **SingleStore**, crear una tabla y poblarla con **1 millón de registros**.

## Contenido del repositorio

| Archivo | Para qué sirve |
|---|---|
| `conexion.py` | Se conecta a SingleStore, crea la tabla `alumnos` e inserta 3 filas de prueba. |
| `poblar.py` | Inserta 1,000,000 de alumnos aleatorios en la tabla `alumnos`, en lotes de 10,000. |
| `requirements.txt` | Librerías de Python necesarias. |
| `.env.example` | Plantilla de credenciales (cópiala como `.env`). |
| `.gitignore` | Evita subir `.env` (tu contraseña) y `.venv/` a GitHub. |

## Requisitos previos

- Python 3.10 o superior
- Git
- Una cuenta gratuita en [SingleStore Helios](https://portal.singlestore.com/)

---

## Paso 1. Crear la base de datos en SingleStore

1. Entra a <https://portal.singlestore.com/> y crea un **workspace** (el plan gratuito sirve).
2. Abre el **SQL Editor** y crea la base de datos:
   ```sql
   CREATE DATABASE db_unmsm;
   ```
3. En tu workspace, entra a **Connect → Your App** y copia estos datos:
   **host**, **port** (3306), **user** y **password**.

## Paso 2. Clonar el repositorio

```bash
git clone https://github.com/agarfiastito/singlestore-unmsm.git
cd singlestore-unmsm
```

## Paso 3. Crear el entorno virtual e instalar dependencias

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**Mac / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Paso 4. Configurar tus credenciales

Copia la plantilla:

```bash
copy .env.example .env     # Windows
cp .env.example .env       # Mac / Linux
```

Abre `.env` y reemplaza los valores con los de tu workspace:

```
S2_HOST=svc-xxxxxxxx.svc.singlestore.com
S2_PORT=3306
S2_USER=admin
S2_PASSWORD=tu_password
S2_DATABASE=db_unmsm
```

> ⚠️ **Nunca subas el archivo `.env` a GitHub.** El `.gitignore` ya lo excluye; antes de hacer commit, revisa con `git status` que `.env` no aparezca.

## Paso 5. Probar la conexión

```bash
python conexion.py
```

Salida esperada:

```
Alumnos en db_unmsm:
  (1, 'Antonio', 'Ingenieria de Sistemas')
  (2, 'Maria', 'Ingenieria de Software')
  (3, 'Luis', 'Ciencia de la Computacion')
```

Si ves esto, la conexión funciona y la tabla `alumnos` ya existe.

## Paso 6. Poblar la tabla con 1 millón de registros

```bash
python poblar.py
```

El script:

- genera alumnos aleatorios (nombre + apellido + carrera) con `id` del 1 al 1,000,000;
- los envía en **lotes de 10,000** filas con `executemany`, o sea 100 envíos al servidor en vez de un millón;
- usa `REPLACE INTO`, así que se puede ejecutar varias veces sin errores de clave duplicada.

Salida esperada (en nuestra prueba tardó unos **70 segundos**):

```
...
Insertados 100,000 / 1,000,000  (11.8s)
...
Insertados 1,000,000 / 1,000,000  (69.0s)

Total de filas en alumnos: 1,000,000
Tiempo total: 69.6s
```

> Nota: `poblar.py` sobrescribe los ids 1, 2 y 3 que creó `conexion.py`. Si quieres recuperarlos, vuelve a ejecutar `python conexion.py`.

## Paso 7. Consultar los datos

En el **SQL Editor** de SingleStore puedes probar:

```sql
USE db_unmsm;

-- Total de registros
SELECT COUNT(*) FROM alumnos;

-- Alumnos por carrera
SELECT carrera, COUNT(*) AS total
FROM alumnos
GROUP BY carrera
ORDER BY total DESC;

-- Nombres más frecuentes
SELECT nombre, COUNT(*) AS total
FROM alumnos
GROUP BY nombre
ORDER BY total DESC
LIMIT 10;
```

Fíjate en lo rápido que SingleStore agrega un millón de filas.

---

## Problemas frecuentes

| Error | Causa probable | Solución |
|---|---|---|
| `ModuleNotFoundError: singlestoredb` | No activaste el entorno virtual | Ejecuta `.venv\Scripts\activate` y luego `pip install -r requirements.txt` |
| `Access denied for user` | Usuario o contraseña incorrectos | Revisa `S2_USER` y `S2_PASSWORD` en `.env` |
| `Unknown database 'db_unmsm'` | No creaste la base de datos | Ejecuta `CREATE DATABASE db_unmsm;` en el SQL Editor |
| `Can't connect` / timeout | Host mal copiado, o el workspace está suspendido | Revisa `S2_HOST` y reanuda (Resume) el workspace en el portal |
| `int() argument ... NoneType` | No existe el archivo `.env` | Crea `.env` como se explica en el Paso 4 |

## Para ir más rápido (opcional)

- Sube `LOTE` a `50_000` en `poblar.py`: son menos viajes al servidor.
- Cambia `TOTAL` para probar con otras cantidades (por ejemplo, 5 millones).

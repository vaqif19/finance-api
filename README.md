# Personal Financial Records API

A modular REST API built with **FastAPI** and **SQLite** (`aiosqlite`) for managing personal income and expense records without an ORM.

## Setup and Running

~~~bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
~~~

Once running, open Swagger UI at: `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`

## Authentication

All endpoints require the `X-Token` HTTP header.
- **Environment variable:** `API_TOKEN`
- **Default token (if `API_TOKEN` is not set):** `secret-token-123`

## AI Usage Disclosure

AI tools were used as a learning assistant to understand FastAPI dependency injection, `aiosqlite` asynchronous queries, and debugging environment setup issues on Linux.

## Questions and Answers

### 1. Why did you choose middleware or a dependency for token authentication? What is one advantage of your choice?
I chose a FastAPI dependency (`Depends(verify_token)`) in `auth.py` and attached it at the router level. One key advantage is that FastAPI automatically integrates `Header` dependencies into the OpenAPI schema, making the `X-Token` input field appear directly in Swagger UI (`/docs`) for easy testing while keeping public routes like `/docs` accessible without extra path exclusions.

### 2. Why are parameterized queries safer than building SQL with f-strings? Give an example of an input that could cause harm.
Parameterized queries (`WHERE id = ?`) pass user input separately from the SQL command, so SQLite treats it strictly as data rather than executable SQL syntax. With f-strings, an input like `1 OR 1=1; DROP TABLE records; --` could alter the query logic, expose all rows, or delete the entire table.

### 3. What is the difference between your RecordCreate and RecordResponse models, and why keep them separate?
`RecordCreate` defines only the fields sent by the client (`title`, `amount`, `type`, `date`, `category`), whereas `RecordResponse` inherits those fields and adds the database-generated `id`. Keeping them separate prevents clients from supplying or spoofing an `id` during creation while guaranteeing that API responses always include the assigned `id`.

### 4. What happens, step by step, when a client sends POST /records with a valid token and body? Name each file the request passes through.
First, the request enters `main.py`, where the HTTP logging middleware records the start time and passes the request to the registered records router. Next, `routers/records.py` invokes the `verify_token` dependency in `auth.py` to validate the `X-Token` header and uses `RecordCreate` in `schemas.py` to validate the JSON payload. Finally, `routers/records.py` calls `create_record()` in `database.py` to execute a parameterized `INSERT` into SQLite, validates the returned dictionary with `RecordResponse` (`schemas.py`), and `main.py` logs the `201` status and duration before returning the JSON response.

### 5. What was the hardest bug you hit, and how did you fix it?
The hardest issue was setting up the Python virtual environment on Debian/Ubuntu because `ensurepip` (`python3.14-venv`) was missing and the local apt mirror timed out. I fixed it by switching the apt source to the main Ubuntu archive, installing `python3.14-venv` and `python-is-python3`, and recreating the `venv` cleanly.

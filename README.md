<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio SQL">
  </picture>
  <h1>Papilio SQL</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Translate native SQL driver errors into shared Python exceptions and locate application model modules independently of an ORM.

## Install from a checkout

Python >=3.13 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
import sqlite3
from contextlib import closing
from papilio_sql import translate
from papilio_sql.exceptions import ConflictExc

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE books (id INTEGER PRIMARY KEY)")
    db.execute("INSERT INTO books VALUES (1)")
    try:
        with translate("sqlite", sqlite3.Error):
            db.execute("INSERT INTO books VALUES (1)")
    except ConflictExc as error:
        assert isinstance(error.__cause__, sqlite3.IntegrityError)
```

## Driver errors and module discovery

Call `decode(dialect, error)` to inspect a classified exception without raising it. Use `translate` around a driver operation to raise it with the original error as `__cause__`. Transaction ownership stays with the caller. Supported dialect keys are `postgresql` (also `postgres`), `sqlite`, `mysql`, `mariadb`, `mssql`, `oracle` and `oracle+odbc`.

For PostgreSQL, the decoder reads the SQLSTATE and location from the driver exception or its chained cause. A unique violation can therefore expose `error.table` and `error.constraint` without parsing a query string.

Use `discovery.find_files("apps", filename="models.py")` to select modules without loading them. Pass the returned names to `discovery.handle` at startup when imports are needed. See the [discovery guide](docs/discovery.md) for import roots and single-file selection.

## Related packages

[`papilio-sqlalchemy`](https://github.com/PapilioAPI/papilio-sqlalchemy) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-sql/issues)

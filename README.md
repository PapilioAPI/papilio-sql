<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio SQL">
  </picture>
  <h1>Papilio SQL</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-sql/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-sql?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-sql/"><img alt="Python 3.13+" src="https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-sql/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Translate native SQL driver errors into shared Python exceptions and locate application model modules independently of an ORM.

## Installation

```sh
python -m pip install papilio-sql
```

## Quickstart

Insert the same primary key twice in SQLite. The caller catches ConflictExc and can still inspect the original driver exception.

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

Use `discovery.find_files("apps", filename="models.py")` to select modules without loading them. Pass the returned names to `discovery.handle` at startup when imports are needed. See the [discovery guide](https://github.com/PapilioAPI/papilio-sql/blob/main/docs/discovery.md) for import roots and single-file selection.

## Guides

- [Discover models across feature modules](https://github.com/PapilioAPI/papilio-sql/blob/main/docs/discovery.md)

## Related packages

[`papilio-sqlalchemy`](https://github.com/PapilioAPI/papilio-sqlalchemy) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-sql/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-sql/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-sql/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-sql/blob/main/SECURITY.md)

# Papilio SQL guide

Classify SQL driver failures by dialect and discover database modules. Applications can catch the same exception class across ORM integrations.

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

## Guides

- [SQLAlchemy connection guide](https://github.com/PapilioAPI/papilio-sqlalchemy/blob/main/docs/databases.md)
- [Discover models across feature modules](discovery.md)

## Driver errors

Use `decode(dialect, exception)` to return a classified exception without raising it. The dialect keys are `sqlite`, `postgresql` (alias `postgres`), `mysql`, `mariadb`, `mssql`, `oracle` and `oracle+odbc`. A driver-specific classification takes precedence over the optional `fallback` class. An unknown dialect returns the fallback with the dialect name.

`translate` catches only the supplied driver exception class or tuple. It chains the original error so callers can inspect native diagnostics. It does not own connections, commit, rollback or retry. Put it around the smallest driver operation whose errors you intend to translate.

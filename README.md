<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio SQL">
  </picture>
  <h1>Papilio SQL</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Classify SQL driver failures by dialect and discover database modules. Applications can catch the same exception class across ORM integrations.

Decode native driver exceptions by dialect. Use translate around a driver call when you want a common exception and the original cause.

## Install from source

Development build • Python >=3.13. Run in a virtual environment from the repository root.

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

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-sql/issues)

import sqlite3
from contextlib import closing

import pytest

from papilio_sql import DatabaseExc, decode, translate
from papilio_sql.exceptions import ConflictExc, DataExc, NotNullExc


def test_native_unique_violation_preserves_diagnostics_without_values() -> None:
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(
            "CREATE TABLE entry (name TEXT NOT NULL, code TEXT, UNIQUE(name, code))"
        )
        statement = "INSERT INTO entry VALUES (?, ?)"
        db.execute(statement, ("private", "value"))
        with pytest.raises(ConflictExc) as caught, translate("sqlite", sqlite3.Error):
            db.execute(statement, ("private", "value"))
        error = caught.value
        assert isinstance(error.__cause__, sqlite3.IntegrityError)
        assert error.dialect == "sqlite"
        assert error.columns == ("name", "code")
        assert error.table == "entry"
        assert error.native_code == sqlite3.SQLITE_CONSTRAINT_UNIQUE
        assert "private" not in str(error)
        with pytest.raises(NotNullExc), translate("sqlite", sqlite3.Error):
            db.execute(statement, (None, "optional"))


def test_translate_preserves_application_exceptions_and_unknown_drivers() -> None:
    with pytest.raises(ValueError, match="input"), translate("sqlite", sqlite3.Error):
        raise ValueError("input")
    result = decode("other", ValueError("hidden"), fallback=DataExc)
    assert isinstance(result, DataExc)
    assert result.dialect == "other"
    assert "hidden" not in str(result)


@pytest.mark.parametrize(
    "dialect", ["sqlite", "mysql", "mariadb", "oracle", "oracle+odbc", "mssql"]
)
def test_unclassified_driver_error_keeps_the_selected_category(dialect: str) -> None:
    result = decode(dialect, Exception(), fallback=DataExc)
    assert isinstance(result, DataExc)


def test_postgres_alias_and_driver_diagnostics() -> None:
    class UniqueError(Exception):
        sqlstate = "23505"
        table_name = "entry"
        constraint_name = "entry_number_key"

    for dialect in ("postgresql", "postgres"):
        result = decode(dialect, UniqueError())
        assert isinstance(result, ConflictExc)
        assert result.sqlstate == "23505"
        assert result.table == "entry"
        assert result.constraint == "entry_number_key"
    assert isinstance(decode("postgresql", Exception()), DatabaseExc)


def test_postgres_reads_chained_psycopg_diagnostics() -> None:
    class Diagnostics:
        constraint_name = "orders_number_key"
        table_name = "orders"
        schema_name = "sales"

    class DriverError(Exception):
        pgcode = "23505"
        diag = Diagnostics()

    wrapper = RuntimeError("statement failed")
    wrapper.__cause__ = DriverError()
    result = decode("postgres", wrapper)
    assert isinstance(result, ConflictExc)
    assert result.schema == "sales"
    assert result.table == "orders"
    assert result.constraint == "orders_number_key"

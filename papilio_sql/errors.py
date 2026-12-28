"""Translate driver errors without importing an ORM or registering global hooks."""

from collections.abc import Callable, Generator
from contextlib import contextmanager

from .dialects import mariadb, mssql, mysql, oracle, postgresql, sqlite
from .exceptions import DatabaseExc

type Decoder = Callable[[BaseException, type[DatabaseExc]], DatabaseExc]
_DECODERS: dict[str, Decoder] = {
    "postgresql": postgresql.decode,
    "postgres": postgresql.decode,
    "sqlite": sqlite.decode,
    "mysql": mysql.decode,
    "mariadb": mariadb.decode,
    "mssql": mssql.decode,
    "oracle": oracle.decode,
    "oracle+odbc": oracle.decode_odbc,
}


def decode(
    dialect: str, error: BaseException, /, *, fallback: type[DatabaseExc] = DatabaseExc
) -> DatabaseExc:
    """Classify a driver failure while keeping the caller's fallback category."""
    decoder = _DECODERS.get(dialect)
    if decoder is None:
        return fallback(dialect=dialect)
    return decoder(error, fallback)


@contextmanager
def translate(
    dialect: str, driver_error: type[Exception] | tuple[type[Exception], ...], /
) -> Generator[None]:
    """Translate only the selected driver errors and preserve the original cause."""
    try:
        yield
    except driver_error as cause:
        failure = decode(dialect, cause)
        raise failure from cause

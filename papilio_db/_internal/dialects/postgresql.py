from ...tools.exceptions import (
    CheckExc,
    ConflictExc,
    ConnectionExc,
    DatabaseExc,
    ForeignKeyExc,
    InterruptedExc,
    LockExc,
    MissingObjectExc,
    NotNullExc,
    PermissionExc,
)
from .._diagnostics import as_sqlstate, as_str, state_type

_CODES: dict[str, type[DatabaseExc]] = {
    "23502": NotNullExc,
    "23503": ForeignKeyExc,
    "23505": ConflictExc,
    "23514": CheckExc,
    "23P01": ConflictExc,
    "42501": PermissionExc,
    "42703": MissingObjectExc,
    "42883": MissingObjectExc,
    "42P01": MissingObjectExc,
    "42P02": MissingObjectExc,
    "55P03": LockExc,
    "57014": InterruptedExc,
    "57P01": ConnectionExc,
    "57P02": ConnectionExc,
    "57P03": ConnectionExc,
}


def decode(error: BaseException, fallback: type[DatabaseExc]) -> DatabaseExc:
    # SQLAlchemy's asyncpg adapter copies SQLSTATE and chains the native error.
    # Psycopg exposes protocol fields through diag on the original error.
    source = error.__cause__ or error
    diag: object = getattr(error, "diag", None) or source
    state = None
    for origin, attribute in (
        (error, "sqlstate"),
        (error, "pgcode"),
        (source, "sqlstate"),
    ):
        code = getattr(origin, attribute, None)
        state = as_sqlstate(code)
        if state:
            break
    category = _CODES.get(state) if state else None
    exc = category or state_type(state, fallback)
    raw_column_name = getattr(diag, "column_name", None)
    column = as_str(raw_column_name)
    raw_schema_name = getattr(diag, "schema_name", None)
    schema = as_str(raw_schema_name)
    raw_table_name = getattr(diag, "table_name", None)
    table = as_str(raw_table_name)
    raw_constraint_name = getattr(diag, "constraint_name", None)
    constraint = as_str(raw_constraint_name)
    return exc(
        dialect="postgresql",
        native_code=state,
        sqlstate=state,
        schema=schema,
        table=table,
        constraint=constraint,
        columns=(column,) if column else None,
    )

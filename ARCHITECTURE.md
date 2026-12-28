# Papilio SQL architecture

Classify SQL driver failures by dialect and discover database modules. Applications can catch the same exception class across ORM integrations.

## Usage boundary

Decode native driver exceptions by dialect. Use translate around a driver call when you want a common exception and the original cause.

## Package boundary

The repository builds `papilio_sql` from the directory of the same name at the repository root. Start at [the public API](papilio_sql/__init__.py).

The package groups its public code under `diagnostics.py`, `dialects`, `discovery.py`, `exceptions.py`.

## Family dependencies

```mermaid
graph LR
    papilio-sql --> papilio-helpers

```

## Import migration

This project owns the shared functionality extracted from `papilio-db`. Import it through `papilio_sql`. [See usage](docs/README.md).

## Discovery and driver errors

Path discovery resolves the import roots once per scan. File selectors return module names without importing application code. Driver exceptions are decoded only on failure. PostgreSQL diagnostics may come from the outer adapter or its native cause, including the Psycopg diagnostics object.

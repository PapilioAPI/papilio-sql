<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio SQL">
  </picture>
  <h1>Papilio SQL</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

با این بسته می‌توانید خطاهای درایورهای SQL را به خطاهای مشترک پایتون تبدیل کنید و ماژول‌های حاوی مدل‌ها را مستقل از ORM پیدا کنید.

## نصب از کد محلی

پایتون >=3.13 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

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

## خطاهای درایور و کشف ماژول‌ها

برای دریافت خطای تبدیل‌شده از `decode(dialect, error)` استفاده کنید. با `translate` خطا همان‌جا رخ می‌دهد و علت اولیه در `__cause__` باقی می‌ماند. کنترل تراکنش با فراخواننده است. کلیدهای قابل استفاده `postgresql`، `postgres`، `sqlite`، `mysql`، `mariadb`، `mssql`، `oracle` و `oracle+odbc` هستند.

برای PostgreSQL کد SQLSTATE و محل خطا از خطای اصلی درایور یا علت زنجیره‌شدهٔ آن خوانده می‌شوند. هنگام نقض یکتایی، در صورت وجود اطلاعات، نام جدول و قید در `error.table` و `error.constraint` در دسترس‌اند.

با `discovery.find_files("apps", filename="models.py")` نام ماژول‌ها را بدون بارگذاری بگیرید. برای بارگذاری هنگام راه‌اندازی، نام‌ها را به `discovery.handle` بدهید. [راهنمای کشف ماژول‌ها](docs/discovery.md) مسیر پایه و انتخاب یک فایل را هم توضیح می‌دهد.

## بسته‌های مرتبط

[`papilio-sqlalchemy`](https://github.com/PapilioAPI/papilio-sqlalchemy) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-sql/issues)

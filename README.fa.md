<div align="center" dir="rtl">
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
    <a href="https://github.com/PapilioAPI/papilio-sql/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-sql/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

با این بسته می‌توانید خطاهای درایورهای SQL را به خطاهای مشترک پایتون تبدیل کنید و ماژول‌های حاوی مدل‌ها را مستقل از ORM پیدا کنید.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-sql
```

</div>

## نمونهٔ استفاده

در SQLite یک کلید اصلی را دوبار درج کنید. برنامه می‌تواند ConflictExc را بگیرد و به خطای اصلی درایور هم دسترسی داشته باشد.

<div dir="ltr">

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

</div>

## خطاهای درایور و کشف ماژول‌ها

برای دریافت خطای تبدیل‌شده از `decode(dialect, error)` استفاده کنید. با `translate` خطا همان‌جا رخ می‌دهد و علت اولیه در `__cause__` باقی می‌ماند. کنترل تراکنش با فراخواننده است. کلیدهای قابل استفاده `postgresql`، `postgres`، `sqlite`، `mysql`، `mariadb`، `mssql`، `oracle` و `oracle+odbc` هستند.

برای PostgreSQL کد SQLSTATE و محل خطا از خطای اصلی درایور یا علت زنجیره‌شدهٔ آن خوانده می‌شوند. هنگام نقض یکتایی، در صورت وجود اطلاعات، نام جدول و قید در `error.table` و `error.constraint` در دسترس‌اند.

با `discovery.find_files("apps", filename="models.py")` نام ماژول‌ها را بدون بارگذاری بگیرید. برای بارگذاری هنگام راه‌اندازی، نام‌ها را به `discovery.handle` بدهید. [راهنمای کشف ماژول‌ها](https://github.com/PapilioAPI/papilio-sql/blob/main/docs/discovery.md) مسیر پایه و انتخاب یک فایل را هم توضیح می‌دهد.

## راهنماهای کاربردی

- [Discover models across feature modules](https://github.com/PapilioAPI/papilio-sql/blob/main/docs/discovery.md)

## بسته‌های مرتبط

[`papilio-sqlalchemy`](https://github.com/PapilioAPI/papilio-sqlalchemy) · [`papilio-tortoise`](https://github.com/PapilioAPI/papilio-tortoise) · [`papilio-oxyde`](https://github.com/PapilioAPI/papilio-oxyde) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-sql/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-sql/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-sql/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-sql/blob/main/SECURITY.md)

</div>

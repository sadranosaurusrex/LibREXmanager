# LibREXmanager

A minimal, zero-dependency object-oriented Python package and CLI for cataloging books and persisting them as JSON.

ماژول سبک و شیءگرای پایتون (بدون وابستگی خارجی) همراه با رابط خط فرمان برای دسته‌بندی کتاب‌ها و ذخیره در فایل JSON.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Package](https://img.shields.io/badge/Version-0.1.0-blue)
![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

[English](#english) · [فارسی](#persian)

---

<a id="english"></a>

## Overview

**LibREXmanager** (`librexmanager` on package install) is a lightweight, object-oriented library cataloging module written in pure Python. It can be used either as an interactive terminal app via the `librex` console script or imported as an external module inside another Python project.

## Features

- **Pure Standard Library:** Uses only Python's built-in `json`, `os`, and `sys` modules.
- **Book & Library API:** Clean `Book` and `Library` classes with rating clamping (`0–5`), custom or computed shelf addresses, and duplicate-title protection.
- **JSON Persistence:** Saves and loads the entire catalog to/from `library_data.json` (UTF-8, pretty-printed) with graceful handling of missing or corrupted files.
- **Interactive CLI:** Menu-driven `librex` command to list, add, and remove books from the terminal.

## Project Structure

```text
LibREXmanager/
├── LICENSE
├── README.md
├── library_data.json
├── pyproject.toml
├── src/
│   └── librexmanager/
│       ├── __init__.py       # Re-exports Book and Library
│       ├── core.py           # Interactive CLI entrypoint (`librex`)
│       ├── library.py        # Book and Library domain classes
│       └── utils.py          # JSON save/load helpers
└── tests/
    └── test_core.py
```

## Tech Stack

- **Language:** Python `>=3.8`
- **Build System:** `setuptools >=61.0` (`setuptools.build_meta`)
- **Storage:** Local JSON file (`library_data.json`)

## Prerequisites & Setup

### Install Locally

Run from the repository root:

```bash
pip install -e .
```

### Run the Interactive CLI

Installing the package registers the `librex` console script (`librexmanager.core:main`):

```bash
librex
```

Menu options:

1. `List Books` — prints each book's title, author, location (`address`), and rating (`rate/5`).
2. `Add Book` — prompts for title, author, genre, shelf, row (int), column (int), and rating (`0–5`), then saves to `library_data.json`.
3. `Remove Book` — removes a book by exact title and updates `library_data.json`.
4. `Exit` — closes the program.

## API Reference

### `librexmanager.library.Book`

```python
Book(
    title: str,
    author: str,
    genre: str,
    shelf: str,
    row: int,
    column: int,
    rate: int = 0,
    address: str | None = None,
)
```

- `rate` is clamped to `0..5` (`max(0, min(rate, 5))`).
- `address` (property): returns the custom `address` if provided, otherwise `f"{self.shelf}, {self.row}, {self.column}"`.
- `to_dict() -> dict`: serializes book fields (`title`, `author`, `genre`, `shelf`, `row`, `column`, `rate`, `address`) for JSON storage.
- `__repr__() -> str`: returns `Book(title='...', author='...')`.

### `librexmanager.library.Library`

- `books: dict[str, Book]` — internal dictionary keyed by `book.title`.
- `add_book(book: Book)` — raises `ValueError` if a book with the same title already exists.
- `remove_book(title: str)` — raises `KeyError` if no book with that title exists.
- `get_all_books() -> list[Book]` — returns all stored `Book` instances.

### `librexmanager.utils`

- `STORAGE_FILE = "library_data.json"`
- `save_library(library: Library, filename: str = STORAGE_FILE)` — writes JSON array (`indent=4`, `utf-8`).
- `load_library(filename: str = STORAGE_FILE) -> Library` — reads JSON file if it exists; prints a warning and returns an empty `Library` on `json.JSONDecodeError` or `ValueError`.

### Usage Example

```python
from librexmanager.library import Book, Library
from librexmanager.utils import load_library, save_library

lib = load_library()
book = Book(
    title="Dune",
    author="Frank Herbert",
    genre="Sci-Fi",
    shelf="A",
    row=1,
    column=3,
    rate=5,
)
lib.add_book(book)
save_library(lib)
```

## Notable Caveats

- In `src/librexmanager/__init__.py`, `__all__` is currently defined as `["Book", ["Library"]]` (nested list around `"Library"`), so prefer explicit imports (`from librexmanager.library import Book, Library`) rather than `from librexmanager import *`.
- `src/librexmanager.egg-info/` and `__pycache__/*.pyc` artifacts are tracked in the repository.
- `LICENSE` contains a Markdown wrapper around the MIT License text, which can prevent automated license detectors from recognizing it as `MIT`.

## License

MIT License — see [LICENSE](LICENSE).

---

<a id="persian"></a>
<div dir="rtl">

## معرفی پروژه

**LibREXmanager** (نام بسته هنگام نصب: `librexmanager`) یک ماژول سبک و شیءگرا برای دسته‌بندی و مدیریت کتاب‌ها به زبان پایتون خالص است. می‌توانید آن را هم به‌عنوان برنامهٔ تعاملی خط فرمان (`librex`) اجرا کنید و هم به‌عنوان ماژول خارجی در پروژه‌های دیگر پایتون ایمپورت نمایید.

## ویژگی‌ها

- **بدون وابستگی خارجی:** تنها از ماژول‌های استاندارد پایتون (`json`، `os` و `sys`) استفاده می‌کند.
- **API تمیز `Book` و `Library`:** کلاس‌های ساده با محدودکردن امتیاز در بازهٔ `0–5`، محاسبه یا سفارشی‌سازی آدرس قفسه و جلوگیری از ثبت عنوان تکراری.
- **ذخیره‌سازی در JSON:** ذخیره و بارگذاری فهرست کتاب‌ها در `library_data.json` (کدگذاری UTF-8) با مدیریت ایمن فایل‌های مفقود یا خراب.
- **رابط خط فرمان تعاملی:** دستور `librex` برای مشاهده، افزودن و حذف کتاب‌ها از ترمینال.

## ساختار پوشه‌ها

<div dir="ltr">

```text
LibREXmanager/
├── LICENSE
├── README.md
├── library_data.json
├── pyproject.toml
├── src/
│   └── librexmanager/
│       ├── __init__.py       # خروجی مجدد Book و Library
│       ├── core.py           # نقطهٔ ورود CLI تعاملی (`librex`)
│       ├── library.py        # کلاس‌های دامنه Book و Library
│       └── utils.py          # توابع ذخیره/بارگذاری JSON
└── tests/
    └── test_core.py
```

</div>

## پشتهٔ فناوری

- **زبان:** Python `>=3.8`
- **سیستم بیلد:** `setuptools >=61.0` (`setuptools.build_meta`)
- **ذخیره‌سازی:** فایل محلی JSON (`library_data.json`)

## پیش‌نیازها و راه‌اندازی

### نصب محلی

از ریشهٔ مخزن اجرا کنید:

<div dir="ltr">

```bash
pip install -e .
```

</div>

### اجرای CLI تعاملی

پس از نصب، دستور `librex` (`librexmanager.core:main`) در دسترس است:

<div dir="ltr">

```bash
librex
```

</div>

گزینه‌های منو:

1. `List Books` — نمایش عنوان، نویسنده، جایگاه (`address`) و امتیاز (`rate/5`) کتاب‌ها.
2. `Add Book` — دریافت مشخصات کتاب (عنوان، نویسنده، ژانر، قفسه، ردیف، ستون و امتیاز `0–5`) و ذخیره در `library_data.json`.
3. `Remove Book` — حذف کتاب بر اساس عنوان دقیق و به‌روزرسانی `library_data.json`.
4. `Exit` — خروج از برنامه.

## مرجع API

### `librexmanager.library.Book`

<div dir="ltr">

```python
Book(
    title: str,
    author: str,
    genre: str,
    shelf: str,
    row: int,
    column: int,
    rate: int = 0,
    address: str | None = None,
)
```

</div>

- `rate` در بازهٔ `0..5` محدود می‌شود (`max(0, min(rate, 5))`).
- ویژگی `address`: اگر آدرس سفارشی داده شده باشد همان را برمی‌گرداند؛ در غیر این صورت `f"{self.shelf}, {self.row}, {self.column}"`.
- `to_dict() -> dict`: تبدیل فیلدهای کتاب به دیکشنری برای ذخیره در JSON.
- `__repr__() -> str`: نمایش به‌صورت `Book(title='...', author='...')`.

### `librexmanager.library.Library`

- `books: dict[str, Book]` — دیکشنری داخلی با کلید `book.title`.
- `add_book(book: Book)` — در صورت تکراری بودن عنوان، `ValueError` صادر می‌کند.
- `remove_book(title: str)` — در صورت نبود عنوان، `KeyError` صادر می‌کند.
- `get_all_books() -> list[Book]` — لیست تمام اشیاء `Book` را برمی‌گرداند.

### `librexmanager.utils`

- `STORAGE_FILE = "library_data.json"`
- `save_library(library: Library, filename: str = STORAGE_FILE)` — ذخیره به‌صورت آرایهٔ JSON (`indent=4`، `utf-8`).
- `load_library(filename: str = STORAGE_FILE) -> Library` — خواندن فایل JSON در صورت وجود؛ در صورت خطای `json.JSONDecodeError` یا `ValueError` هشدار چاپ کرده و یک `Library` خالی برمی‌گرداند.

### مثال استفاده

<div dir="ltr">

```python
from librexmanager.library import Book, Library
from librexmanager.utils import load_library, save_library

lib = load_library()
book = Book(
    title="Dune",
    author="Frank Herbert",
    genre="Sci-Fi",
    shelf="A",
    row=1,
    column=3,
    rate=5,
)
lib.add_book(book)
save_library(lib)
```

</div>

## نکات قابل توجه

- در فایل `src/librexmanager/__init__.py`، مقدار `__all__` به‌صورت `["Book", ["Library"]]` (لیست تو در تو) تعریف شده است؛ بهتر است به‌جای `from librexmanager import *` از ایمپورت صریح (`from librexmanager.library import Book, Library`) استفاده کنید.
- پوشهٔ `src/librexmanager.egg-info/` و فایل‌های `__pycache__/*.pyc` در مخزن ثبت شده‌اند.
- فایل `LICENSE` دارای پوشش Markdown اطراف متن مجوز MIT است که ممکن است باعث شود ابزارهای خودکار آن را به‌درستی تشخیص ندهند.

## مجوز

مجوز MIT — فایل [LICENSE](LICENSE) را ببینید.

</div>

---

<sub>Built by [@sadranosaurusrex](https://github.com/sadranosaurusrex)</sub>

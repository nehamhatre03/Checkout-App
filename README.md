# 🛒 Checkout App (Python + MySQL)

A simple beginner-level CLI **Checkout App** built with Python.  
Supports a MySQL-backed mode (original) and a local in-memory mode for quick testing.

---

## Project Overview

This project demonstrates:
- connecting Python to MySQL (auto-create DB & tables),
- a minimal product listing and cart flow,
- a simple checkout simulation.

---

## Repository layout

checkout app/
- main.py                # CLI entry point (switches between DB / local modes)
- README.md
- src/
  - db.py                # MySQL connection & DB setup
  - product.py           # product queries (list/get)
  - cart.py              # Cart class (add/remove/view)
  - checkout.py          # checkout process (payment simulation)

---

## Features

- Automatic DB creation and seeding (when using MySQL mode)
- Product listing, add to cart, view cart, remove item, checkout
- Local in-memory product mode for testing without MySQL

---

## Requirements

- Python 3.8+
- (Optional) MySQL server if you want the DB mode
- Dependencies:
```bash
pip install mysql-connector-python
```

---

## How to run

- Update credentials in `src/db.py`:
```python
user = "root"
password = "yourpassword"
host = "localhost"
database = "checkout_app"
```
- Run:
```bash
python main.py
```
On first run the app will create the database/tables and seed products.

---

## Example output (first run, MySQL mode)
- "Database checkout_app created."
- "Tables created"
- CLI shows product list and options to add/view/remove/checkout.

---

## Future improvements

- Add product and order tables in DB
- Persist cart/orders to DB
- Implement a real payment flow
- Add tests and a GUI/web frontend

---

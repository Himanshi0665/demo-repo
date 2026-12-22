# demo-repo: shop

A tiny Python shop library, standard library only:

- `shop/catalog.py`: products in SQLite (add, get, search, reduce stock)
- `shop/pricing.py`: discounts, tax and bulk discounts, in integer cents
- `shop/orders.py`: order lines, totals, and saving/loading orders as JSON
- `shop/rates.py`: currency rates from a rates service over HTTPS, with a timeout

## Run the tests

```
python -m pip install -r requirements-dev.txt
python -m pytest
```

CI runs the same tests on every push to `main` and on every pull request (`.github/workflows/tests.yml`).

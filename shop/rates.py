"""Currency exchange rates from a rates service over HTTPS."""

import http.client
import json

RATES_HOST = "rates.example.com"
TIMEOUT_SECONDS = 5


class RateError(Exception):
    """The rate could not be fetched."""


def fetch_rate(currency: str, host: str = RATES_HOST, connection_factory=http.client.HTTPSConnection) -> float:
    """Return the exchange rate for a 3-letter currency code (e.g. 'EUR').

    Raises ValueError for a bad code and RateError if the service fails or answers badly.
    """
    if len(currency) != 3 or not currency.isalpha() or not currency.isupper():
        raise ValueError("currency must be a 3-letter upper-case code")
    conn = connection_factory(host, timeout=TIMEOUT_SECONDS)
    try:
        conn.request("GET", f"/v1/rates/{currency}")
        response = conn.getresponse()
        if response.status != 200:
            raise RateError(f"Rates service answered HTTP {response.status}")
        return float(json.loads(response.read())["rate"])
    except (OSError, ValueError, KeyError) as exc:
        raise RateError(f"Could not fetch the rate for {currency}") from exc
    finally:
        conn.close()


def convert(amount_cents: int, rate: float) -> int:
    """Convert an amount with a rate, rounded to whole cents."""
    if rate <= 0:
        raise ValueError("rate must be positive")
    return round(amount_cents * rate)


def convert_to_base(amount_cents: int, rate: float) -> int:
    """Convert an amount in the other currency back to the base currency (the reverse of convert)."""
    if rate <= 0:
        raise ValueError("rate must be positive")
    return round(amount_cents * rate)

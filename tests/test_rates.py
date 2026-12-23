import pytest

from shop.rates import TIMEOUT_SECONDS, RateError, convert, fetch_rate, load_rates_cache, save_rates_cache


class FakeResponse:
    def __init__(self, status, body):
        self.status = status
        self._body = body

    def read(self):
        return self._body


class FakeConnection:
    """Stands in for http.client.HTTPSConnection, so the tests never use the network."""

    def __init__(self, status=200, body=b'{"rate": 0.92}', error=None):
        self.status, self.body, self.error = status, body, error
        self.closed = False
        self.calls = []

    def __call__(self, host, timeout):
        self.calls.append((host, timeout))
        return self

    def request(self, method, path):
        if self.error:
            raise self.error
        self.calls.append((method, path))

    def getresponse(self):
        return FakeResponse(self.status, self.body)

    def close(self):
        self.closed = True


def test_fetch_rate_uses_timeout_and_closes():
    fake = FakeConnection()
    assert fetch_rate("EUR", host="rates.test", connection_factory=fake) == 0.92
    assert fake.calls == [("rates.test", TIMEOUT_SECONDS), ("GET", "/v1/rates/EUR")]
    assert fake.closed


@pytest.mark.parametrize("code", ["eur", "EU", "EURO", "E1R"])
def test_fetch_rate_rejects_bad_code(code):
    with pytest.raises(ValueError):
        fetch_rate(code, connection_factory=FakeConnection())


@pytest.mark.parametrize("fake", [
    FakeConnection(status=503),
    FakeConnection(body=b"not json"),
    FakeConnection(body=b'{"price": 1}'),
    FakeConnection(error=TimeoutError()),
])
def test_fetch_rate_errors_become_rate_error(fake):
    with pytest.raises(RateError):
        fetch_rate("EUR", connection_factory=fake)
    assert fake.closed


def test_convert():
    assert convert(1000, 0.92) == 920


def test_convert_rejects_zero_rate():
    with pytest.raises(ValueError):
        convert(1000, 0)


def test_rates_cache_round_trip(tmp_path):
    path = tmp_path / "rates.cache"
    save_rates_cache({"EUR": 0.92}, path)
    assert load_rates_cache(path) == {"EUR": 0.92}


def test_rates_cache_missing_file(tmp_path):
    assert load_rates_cache(tmp_path / "missing.cache") == {}

import pytest

from black_scholes_model import black_scholes_price, greeks, implied_volatility


def test_call_price_at_the_money():
    price = black_scholes_price(spot=100, strike=100, rate=0.01, volatility=0.2, time=1.0, option_type="call")
    assert price == pytest.approx(8.433318690109601, rel=1e-6)


def test_put_price_at_the_money():
    price = black_scholes_price(spot=100, strike=100, rate=0.01, volatility=0.2, time=1.0, option_type="put")
    assert price == pytest.approx(7.438302065026413, rel=1e-6)


def test_greeks_call():
    greek_values = greeks(spot=100, strike=100, rate=0.01, volatility=0.2, time=1.0, option_type="call")
    assert greek_values.delta == pytest.approx(0.5596176923702425, rel=1e-6)
    assert greek_values.gamma == pytest.approx(0.019723966545394447, rel=1e-6)
    assert greek_values.vega == pytest.approx(39.447933090788894, rel=1e-6)


def test_implied_volatility():
    market_price = black_scholes_price(spot=100, strike=100, rate=0.01, volatility=0.2, time=1.0, option_type="call")
    iv = implied_volatility(market_price, spot=100, strike=100, rate=0.01, time=1.0, option_type="call")
    assert iv == pytest.approx(0.2, rel=1e-6)


def test_zero_time_returns_intrinsic_value():
    call_price = black_scholes_price(spot=105, strike=100, rate=0.01, volatility=0.2, time=0.0, option_type="call")
    put_price = black_scholes_price(spot=95, strike=100, rate=0.01, volatility=0.2, time=0.0, option_type="put")
    assert call_price == 5.0
    assert put_price == 5.0

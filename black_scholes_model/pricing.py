from __future__ import annotations

from dataclasses import dataclass
from math import erf, exp, log, pi, sqrt
from typing import Literal

OptionType = Literal["call", "put"]


def _norm_pdf(x: float) -> float:
    return exp(-0.5 * x * x) / sqrt(2 * pi)


def _norm_cdf(x: float) -> float:
    return 0.5 * (1 + erf(x / sqrt(2)))


def d1(spot: float, strike: float, rate: float, volatility: float, time: float) -> float:
    return (log(spot / strike) + (rate + 0.5 * volatility**2) * time) / (volatility * sqrt(time))


def d2(spot: float, strike: float, rate: float, volatility: float, time: float) -> float:
    return d1(spot, strike, rate, volatility, time) - volatility * sqrt(time)


def black_scholes_price(
    spot: float,
    strike: float,
    rate: float,
    volatility: float,
    time: float,
    option_type: OptionType = "call",
) -> float:
    if time <= 0 or volatility <= 0:
        intrinsic = max(0.0, spot - strike) if option_type == "call" else max(0.0, strike - spot)
        return intrinsic

    forward = spot * exp(rate * time)
    a = d1(spot, strike, rate, volatility, time)
    b = d2(spot, strike, rate, volatility, time)
    if option_type == "call":
        return spot * _norm_cdf(a) - strike * exp(-rate * time) * _norm_cdf(b)
    return strike * exp(-rate * time) * _norm_cdf(-b) - spot * _norm_cdf(-a)


@dataclass(frozen=True)
class OptionGreeks:
    delta: float
    gamma: float
    vega: float
    theta: float
    rho: float


def greeks(
    spot: float,
    strike: float,
    rate: float,
    volatility: float,
    time: float,
    option_type: OptionType = "call",
) -> OptionGreeks:
    if time <= 0 or volatility <= 0:
        delta = 1.0 if option_type == "call" and spot > strike else 0.0
        delta = -1.0 if option_type == "put" and spot < strike else delta
        return OptionGreeks(delta=delta, gamma=0.0, vega=0.0, theta=0.0, rho=0.0)

    a = d1(spot, strike, rate, volatility, time)
    b = d2(spot, strike, rate, volatility, time)
    pdf = _norm_pdf(a)
    discount = exp(-rate * time)
    sqrt_t = sqrt(time)

    gamma = pdf / (spot * volatility * sqrt_t)
    vega = spot * pdf * sqrt_t
    theta_call = -spot * pdf * volatility / (2 * sqrt_t) - rate * strike * discount * _norm_cdf(b)
    theta_put = -spot * pdf * volatility / (2 * sqrt_t) + rate * strike * discount * _norm_cdf(-b)
    rho_call = strike * time * discount * _norm_cdf(b)
    rho_put = -strike * time * discount * _norm_cdf(-b)

    if option_type == "call":
        delta = _norm_cdf(a)
        theta = theta_call
        rho = rho_call
    else:
        delta = _norm_cdf(a) - 1
        theta = theta_put
        rho = rho_put

    return OptionGreeks(delta=delta, gamma=gamma, vega=vega, theta=theta, rho=rho)


def implied_volatility(
    market_price: float,
    spot: float,
    strike: float,
    rate: float,
    time: float,
    option_type: OptionType = "call",
    tolerance: float = 1e-8,
    max_iterations: int = 100,
) -> float:
    if market_price <= 0:
        return 0.0

    lower = 1e-12
    upper = 5.0
    for _ in range(max_iterations):
        mid = 0.5 * (lower + upper)
        price = black_scholes_price(spot, strike, rate, mid, time, option_type)
        if abs(price - market_price) < tolerance:
            return mid
        if price > market_price:
            upper = mid
        else:
            lower = mid
    return 0.5 * (lower + upper)

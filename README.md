# Black-Scholes Model

A lightweight Python implementation of the Black-Scholes option pricing model. This package includes pricing for European calls and puts, the major greeks, and a simple implied volatility solver.

## Features

- `black_scholes_price` for call and put options
- `greeks` returning delta, gamma, vega, theta, and rho
- `implied_volatility` solver using a robust bisection search
- CLI entrypoint for quick pricing from the terminal

## Installation

```bash
python -m pip install -e .
```

## Usage

```bash
python -m black_scholes_model --spot 100 --strike 95 --rate 0.01 --volatility 0.2 --time 0.5 --type call
```

## Example

```python
from black_scholes_model import black_scholes_price, greeks, implied_volatility

price = black_scholes_price(spot=100, strike=95, rate=0.01, volatility=0.2, time=0.5, option_type="call")
greeks = greeks(100, 95, 0.01, 0.2, 0.5, "call")
iv = implied_volatility(10.50, spot=100, strike=95, rate=0.01, time=0.5, option_type="call")
```

## Testing

```bash
pytest
```

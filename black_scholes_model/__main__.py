import argparse
from .pricing import black_scholes_price, greeks, implied_volatility


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Black-Scholes option pricing tool")
    parser.add_argument("--spot", type=float, required=True, help="Current underlying price")
    parser.add_argument("--strike", type=float, required=True, help="Option strike price")
    parser.add_argument("--rate", type=float, required=True, help="Risk-free interest rate (decimal)")
    parser.add_argument("--volatility", type=float, required=True, help="Volatility (decimal)")
    parser.add_argument("--time", type=float, required=True, help="Time to maturity in years")
    parser.add_argument("--type", choices=["call", "put"], default="call", help="Option type")
    parser.add_argument("--market-price", type=float, help="Observed market option price for implied volatility")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    price = black_scholes_price(args.spot, args.strike, args.rate, args.volatility, args.time, args.type)
    greek_values = greeks(args.spot, args.strike, args.rate, args.volatility, args.time, args.type)

    print(f"Black-Scholes {args.type} price: {price:.6f}")
    print(f"Delta: {greek_values.delta:.6f}")
    print(f"Gamma: {greek_values.gamma:.6f}")
    print(f"Vega: {greek_values.vega:.6f}")
    print(f"Theta: {greek_values.theta:.6f}")
    print(f"Rho: {greek_values.rho:.6f}")

    if args.market_price is not None:
        implied_vol = implied_volatility(
            args.market_price,
            args.spot,
            args.strike,
            args.rate,
            args.time,
            args.type,
        )
        print(f"Implied volatility: {implied_vol:.6f}")


if __name__ == "__main__":
    main()

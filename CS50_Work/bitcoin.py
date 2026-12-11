import sys  # CLI tools so we can grab sys.argv and bail out with sys.exit
import requests  # HTTP client to hit CoinCap and pull live JSON data


def main():
    if len(sys.argv) < 2:  # Bro forgot to pass how much BTC to check
        sys.exit("Missing command-line argument")

    try:
        bitcoins = float(sys.argv[1])  # Cast CLI arg to float (supports ints and decimals)
    except ValueError:
        sys.exit("Command-line argument is not a number")  # Typed non-numeric stuff, instant L

    try:
        # Swap YOUR_API_KEY with your actual CoinCap key when testing live
        response = requests.get(
            "https://rest.coincap.io/v3/assets/bitcoin",
            params={"apiKey": "f022b489276ecd57ea2f2b1ac658f22f5e7f762fdc15d8f34581ad7b3fc77a04"},
            timeout=10,
        )
        response.raise_for_status()  # Blow up into RequestException if HTTP status isn't 2xx
        data = response.json()  # Turn JSON payload into a Python dict
        price_usd = float(data["data"]["priceUsd"])  # Grab BTC price in USD
    except requests.RequestException:
        sys.exit("Error fetching Bitcoin price")  # Network or API took an L, exit clean

    total = bitcoins * price_usd  # Multiply BTC amount by current price
    print(f"${total:,.4f}")  # Format with commas and 4 decimal places


if __name__ == "__main__":
    main()
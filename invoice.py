"""Render a plain-text invoice from a JSON file."""

import json
import sys


def main():
    data = json.load(open(sys.argv[1]))
    total = 0
    print(f"Invoice {data['number']} for {data['customer']}")
    for item in data["items"]:
        line = item["qty"] * item["price"]
        total += line
        print(f"  {item['name']:<30} {item['qty']:>3} x {item['price']:>8.2f} = {line:>9.2f}")
    print(f"  {'Total':<30} {total:>27.2f}")


if __name__ == "__main__":
    main()

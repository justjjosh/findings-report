import argparse
import csv

def main() -> None:
    parser = argparse.ArgumentParser(description="Risk-ranked findings report")
    parser.add_argument("assets", help="Path to assets.csv")
    parser.add_argument("findings", help="Path to findings.csv")
    args = parser.parse_args()
    
    print(f"assets: {args.assets}, findings: {args.findings}")
    with open(args.assets) as f:
        assets = csv.DictReader(f)
        for row in assets:
            print(row)

    with open(args.findings) as f:
        findings = csv.DictReader(f)
        for row in findings:
            print(row)


if __name__ == "__main__":
    main()
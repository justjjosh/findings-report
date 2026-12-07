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
    #empty list to hold total scores
    risk_scores = {}
    with open(args.findings) as f:
        findings = csv.DictReader(f)
        for row in findings:
            if row["status"] == "open":
                #get asset_id and severity fromt the row
                asset_id = row["asset_id"]
                severity = row["severity"]

                #critical=4, high=3, medium=2, low=1
                if severity == "critical":
                    weight = 4
                elif severity == "high":
                    weight = 3
                elif severity == "medium":
                    weight = 2
                else:
                    weight = 1

                #add weight to the total score for the asset_id
                risk_scores[asset_id] = risk_scores.get(asset_id, 0) + weight
    #print the risk scores
    print(risk_scores)


if __name__ == "__main__":
    main()
import argparse, csv, sys

def process(input_path, output_path):
    seen = set()
    valid, empty, duplicates = [], [], []
    
    with open(input_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Empty record check
            if not row.get('invoice_id') or not row.get('customer') or not row.get('amount'):
                empty.append(row)
                continue
            # Duplicate check
            if row['invoice_id'] in seen:
                duplicates.append(row)
                continue
            seen.add(row['invoice_id'])
            valid.append(row)

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['invoice_id','customer','amount','date'])
        writer.writeheader()
        writer.writerows(valid)

    print(f"Valid: {len(valid)} | Empty skipped: {len(empty)} | Duplicates skipped: {len(duplicates)}")
    print(f"Output saved to {output_path}")
    return valid, empty, duplicates

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Invoice Processing Tool - Package and Test")
    parser.add_argument('--input', default='practice-data.csv', help='Input CSV file')
    parser.add_argument('--output', default='output.csv', help='Output CSV file')
    args = parser.parse_args()
    process(args.input, args.output)
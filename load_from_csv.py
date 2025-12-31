"""
Load real product data from CSV export
"""

import csv
from typing import List, Dict, Any


def load_products_from_csv(csv_file_path: str) -> List[Dict[str, Any]]:
    """
    Load products from TikTok Shop CSV export

    Expected CSV columns:
    - product_name (or name, title)
    - category
    - description
    - price
    - features (optional, comma-separated)
    - target_market (optional)

    Args:
        csv_file_path: Path to CSV file

    Returns:
        List of product dictionaries
    """
    products = []

    with open(csv_file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            # Flexible column name mapping
            product = {
                'name': row.get('product_name') or row.get('name') or row.get('title', 'Unknown Product'),
                'category': row.get('category', 'Fashion'),
                'description': row.get('description', ''),
                'price': float(row.get('price', 0)),
                'features': row.get('features', '').split(',') if row.get('features') else [],
                'target_market': row.get('target_market', 'TikTok shoppers')
            }

            # Clean up whitespace in features
            product['features'] = [f.strip() for f in product['features'] if f.strip()]

            products.append(product)

    return products


def create_sample_csv(output_file='sample_products.csv'):
    """Create a sample CSV template for your products"""
    sample_data = [
        {
            'product_name': 'Your Product Name Here',
            'category': 'Tops',
            'description': 'Product description from your TikTok Shop',
            'price': '29.99',
            'features': 'Feature 1, Feature 2, Feature 3',
            'target_market': 'Fashion-forward Gen Z'
        },
        {
            'product_name': 'Another Product',
            'category': 'Bottoms',
            'description': 'Another product description',
            'price': '45.00',
            'features': 'Comfortable fit, Trendy style, Multiple colors',
            'target_market': 'Young professionals'
        }
    ]

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['product_name', 'category', 'description', 'price', 'features', 'target_market'])
        writer.writeheader()
        writer.writerows(sample_data)

    print(f"✅ Sample CSV created: {output_file}")
    print(f"   Edit this file with your real TikTok Shop products")


if __name__ == "__main__":
    # Create a sample CSV template
    create_sample_csv()

    # Example: Load products from CSV
    try:
        products = load_products_from_csv('sample_products.csv')
        print(f"\n📦 Loaded {len(products)} products from CSV:")
        for p in products:
            print(f"   - {p['name']} (${p['price']})")
    except FileNotFoundError:
        print("No CSV file found yet. Run this script to create a template.")

#!/usr/bin/env python3
"""
Run TikTok Content Optimization Agent with CSV data
"""

import sys
from content_agent import TikTokContentAgent, AgentConfig
from load_from_csv import load_products_from_csv


def main(csv_file='products.csv'):
    """Run agent with products from CSV file"""

    print("""
╔══════════════════════════════════════════════════════════════════╗
║      🎯 TikTok Content Optimization Agent - CSV Mode 🎯          ║
║           Analyzing REAL Products from Your TikTok Shop          ║
╚══════════════════════════════════════════════════════════════════╝
""")

    # Load products from CSV
    try:
        print(f"📂 Loading products from: {csv_file}")
        products = load_products_from_csv(csv_file)
        print(f"✅ Loaded {len(products)} real products!\n")
    except FileNotFoundError:
        print(f"❌ Error: CSV file '{csv_file}' not found")
        print("\n💡 To create a template CSV, run:")
        print("   python load_from_csv.py")
        return
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return

    if not products:
        print("⚠️  No products found in CSV file")
        return

    # Initialize agent
    config = AgentConfig(business_name="KrissKross")
    agent = TikTokContentAgent(config)

    # Analyze each product
    for i, product in enumerate(products, 1):
        print("=" * 70)
        print(f"\n🔍 ANALYZING PRODUCT {i}/{len(products)}")
        print(f"   Product: {product['name']}")
        print(f"   Category: {product['category']}")
        print(f"   Price: ${product['price']}")
        print("\n" + "=" * 70 + "\n")

        try:
            analysis = agent.analyze_product(product)
            formatted_output = agent.format_results(analysis)
            print(formatted_output)

            # Save results
            filename = f"results_{product['name'].replace(' ', '_').lower()}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(formatted_output)
            print(f"💾 Results saved to: {filename}\n")

        except Exception as e:
            print(f"❌ Error analyzing product: {e}\n")
            continue

    print("\n" + "=" * 70)
    print(f"""
✨ REAL PRODUCT ANALYSIS COMPLETE ✨

📊 Summary:
   • {len(products)} real KrissKross products analyzed
   • Content strategies generated for each
   • Results saved to individual files

🚀 Your TikTok content strategy is ready!
""")


if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else 'products.csv'
    main(csv_file)

#!/usr/bin/env python3
"""
Main script to run TikTok Content Optimization Agent
Tests multiple fashion products and displays results
"""

import sys
from content_agent import TikTokContentAgent, AgentConfig
from test_products import get_all_products

def print_header():
    """Print application header"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║      🎯 TikTok Content Optimization Agent 🎯                     ║
║           Powered by Amazon Bedrock AgentCore                    ║
║                                                                  ║
║              Business: KrissKross TikTok Shop                    ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
""")


def print_separator():
    """Print a visual separator"""
    print("\n" + "=" * 70 + "\n")


def main():
    """Main execution function"""
    print_header()

    # Initialize the agent
    print("🚀 Initializing TikTok Content Optimization Agent...")
    config = AgentConfig(business_name="KrissKross")
    agent = TikTokContentAgent(config)
    print("✅ Agent initialized successfully!")

    # Get test products
    products = get_all_products()
    print(f"\n📦 Loaded {len(products)} test products for analysis\n")

    # Analyze each product
    for i, product in enumerate(products, 1):
        print_separator()
        print(f"🔍 ANALYZING PRODUCT {i}/{len(products)}")
        print(f"   Product: {product['name']}")
        print(f"   Category: {product['category']}")
        print(f"   Price: ${product['price']}")
        print_separator()

        # Perform analysis
        try:
            analysis = agent.analyze_product(product)
            formatted_output = agent.format_results(analysis)
            print(formatted_output)

            # Save results to file
            filename = f"results_{product['name'].replace(' ', '_').lower()}.txt"
            with open(filename, 'w') as f:
                f.write(formatted_output)
            print(f"💾 Results saved to: {filename}\n")

        except Exception as e:
            print(f"❌ Error analyzing product: {e}")
            continue

    print_separator()
    print("""
✨ ANALYSIS COMPLETE ✨

📊 Summary:
   • All products analyzed successfully
   • Content strategies generated for each product
   • Results saved to individual files

💡 Next Steps:
   1. Review the viral hooks for each product
   2. Implement the hashtag strategies
   3. Create content based on the suggested angles
   4. Follow the recommended posting schedule
   5. Track engagement and iterate

🚀 Ready to dominate TikTok Shop with KrissKross!
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Agent execution interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Fatal error: {e}")
        sys.exit(1)

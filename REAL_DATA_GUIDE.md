# Testing Agent with Real TikTok Shop Data

This guide shows you the **best ways** to test the Content Optimization Agent with YOUR actual KrissKross products from TikTok Shop.

## 🥇 Recommended: CSV Export Method

**Best for:** Most users, quickest setup, no API required

### Steps:

1. **Export from TikTok Shop Seller Center:**
   - Log in to your TikTok Shop Seller Center
   - Go to Products → Product List
   - Click "Export" or "Download Products" (button varies by region)
   - Save as CSV file → name it `products.csv`

2. **Prepare CSV file:**

   Your CSV should have these columns:
   ```csv
   product_name,category,description,price,features,target_market
   Oversized Graphic Tee,Tops,Vintage Y2K style tee with band graphics,24.99,"100% cotton,Oversized fit,Vintage print",Gen Z fashion lovers
   Wide Leg Jeans,Bottoms,High-waisted wide leg denim,52.99,"High waist,Wide leg,Stretch denim",Fashion-forward millennials
   ```

   **Note:** Column names can vary. Supported variations:
   - `product_name`, `name`, or `title`
   - `description` or `desc`
   - `price` or `product_price`
   - `features` (comma-separated list)

3. **Create sample CSV template:**
   ```bash
   python load_from_csv.py
   ```
   This creates `sample_products.csv` - edit with your real products!

4. **Run the agent:**
   ```bash
   python run_with_csv.py products.csv
   ```

### Manual CSV Creation:

If you can't export, create manually:

```csv
product_name,category,description,price,features,target_market
Y2K Butterfly Top,Tops,Nostalgic butterfly print crop top,24.99,"Soft cotton,Butterfly print,Cropped",Gen Z Y2K lovers
Cargo Parachute Pants,Bottoms,Ultra-baggy cargo pants with pockets,45.99,"Baggy fit,Cargo pockets,Adjustable straps",Streetwear enthusiasts
Platform Sneakers,Footwear,Chunky platform sneakers,68.99,"3-inch platform,Cushioned,Retro design",Fashion-forward Gen Z
```

## 🥈 Option 2: TikTok Shop API (Advanced)

**Best for:** Large catalogs, automated updates, integration with other systems

### Requirements:
- TikTok Shop Partner account
- API access approval (takes 2-5 business days)
- Technical comfort with APIs

### Setup:

1. **Apply for API Access:**
   - Visit: https://partner.tiktokshop.com/
   - Register as TikTok Shop Partner
   - Create an app → get App Key & Secret

2. **Configure credentials:**
   ```bash
   cp .env.example .env
   ```

   Edit `.env`:
   ```env
   TIKTOK_APP_KEY=your_app_key
   TIKTOK_APP_SECRET=your_app_secret
   TIKTOK_ACCESS_TOKEN=your_access_token
   TIKTOK_SHOP_ID=your_shop_id
   ```

3. **Install dependencies:**
   ```bash
   pip install requests
   ```

4. **Test connection:**
   ```bash
   python tiktok_api_integration.py
   ```

5. **Integration script** (create this):
   ```python
   from tiktok_api_integration import TikTokShopAPI
   from content_agent import TikTokContentAgent, AgentConfig

   # Fetch real products from TikTok API
   api = TikTokShopAPI()
   products = api.get_products(page_size=50)

   # Analyze with agent
   agent = TikTokContentAgent(AgentConfig(business_name="KrissKross"))
   for product in products:
       analysis = agent.analyze_product(product)
       print(agent.format_results(analysis))
   ```

### API Documentation:
- **Official Docs:** https://partner.tiktokshop.com/docv2/page/
- **Product API:** Get product list, details, inventory
- **Rate Limits:** 10 requests/second (varies by tier)

## 🥉 Option 3: Web Scraping (Not Recommended)

**Best for:** When API/CSV aren't available (rarely the case)

### ⚠️ Important Considerations:

- **Legal:** Only scrape YOUR OWN shop
- **Terms of Service:** May violate TikTok ToS
- **Maintenance:** Breaks when TikTok updates their site
- **Rate Limiting:** Can get IP blocked

### If you must scrape:

1. **Install tools:**
   ```bash
   pip install playwright beautifulsoup4
   playwright install
   ```

2. **Review template:**
   ```bash
   python scrape_tiktok_shop.py
   ```

3. **Customize selectors** for current TikTok Shop HTML structure

**Recommendation:** Use CSV method instead! It's easier, legal, and more reliable.

## 📋 Comparison Table

| Method | Ease | Speed | Auto-Update | API Required | Recommended |
|--------|------|-------|-------------|--------------|-------------|
| **CSV Export** | ⭐⭐⭐⭐⭐ | Fast | Manual | ❌ No | ✅ **YES** |
| **TikTok API** | ⭐⭐⭐ | Fast | Yes | ✅ Yes | For large scale |
| **Manual Entry** | ⭐⭐⭐⭐ | Medium | Manual | ❌ No | Small catalogs |
| **Web Scraping** | ⭐ | Slow | Yes | ❌ No | ❌ Avoid |

## 🎯 Quick Start Recommendation

**For most KrissKross users:**

1. Export products from TikTok Shop Seller Center as CSV
2. Run: `python run_with_csv.py products.csv`
3. Done! You'll get real content strategies for your actual products

**For large-scale operations:**

1. Apply for TikTok Shop API access
2. Integrate with `tiktok_api_integration.py`
3. Automate daily content strategy generation

## 📊 Expected Results

With real data, you'll get:

✅ **Product-specific viral hooks** tailored to YOUR items
✅ **Hashtags** that match your actual product categories
✅ **Content angles** based on real product features
✅ **Target audience** aligned with your market
✅ **Engagement strategies** optimized for your products

## 🆘 Troubleshooting

**Q: CSV file not loading?**
- Check column names match expected format
- Ensure UTF-8 encoding
- Remove special characters from product names

**Q: API authentication failing?**
- Verify credentials in `.env` file
- Check token hasn't expired
- Ensure shop_id is correct

**Q: Getting mock data instead of real analysis?**
- This is expected without AWS Bedrock credentials
- Mock data still provides useful template strategies
- Configure AWS Bedrock for AI-generated strategies

## 🚀 Next Steps

Once you have real data loaded:

1. Review generated strategies for each product
2. Adjust prompts in `agent_config.py` for your brand voice
3. A/B test different viral hooks
4. Track which content angles perform best
5. Iterate and improve based on TikTok analytics

---

**Need help?** Check the README.md or create an issue.

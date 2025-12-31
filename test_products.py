"""
Test product data for TikTok Content Optimization Agent
Fashion products for KrissKross TikTok Shop
"""

TIKTOK_FASHION_PRODUCTS = [
    {
        "name": "Y2K Butterfly Crop Top",
        "category": "Tops",
        "description": "Nostalgic Y2K-style butterfly print crop top with baby tee fit",
        "price": 24.99,
        "features": [
            "Soft cotton blend",
            "Butterfly print",
            "Cropped length",
            "Stretchy fabric",
            "Y2K aesthetic"
        ],
        "target_market": "Gen Z fashion lovers obsessed with Y2K revival"
    },
    {
        "name": "Baggy Cargo Pants - Parachute Fit",
        "category": "Bottoms",
        "description": "Ultra-baggy cargo pants with multiple pockets and adjustable straps",
        "price": 45.99,
        "features": [
            "Baggy parachute fit",
            "Multiple cargo pockets",
            "Adjustable ankle straps",
            "Utility style",
            "Unisex design"
        ],
        "target_market": "Streetwear enthusiasts and TikTok fashion trendsetters"
    },
    {
        "name": "Coquette Bow Mini Skirt",
        "category": "Skirts",
        "description": "Romantic coquette-style mini skirt with oversized bow detail",
        "price": 32.99,
        "features": [
            "A-line silhouette",
            "Oversized bow detail",
            "High waisted",
            "Coquette aesthetic",
            "Multiple colors"
        ],
        "target_market": "Coquette and cottage core fashion community"
    },
    {
        "name": "Platform Chunky Sneakers",
        "category": "Footwear",
        "description": "Retro platform sneakers with chunky sole and dad shoe vibes",
        "price": 68.99,
        "features": [
            "3-inch platform sole",
            "Chunky retro design",
            "Cushioned insole",
            "Dad shoe aesthetic",
            "Versatile colorways"
        ],
        "target_market": "Fashion-forward Gen Z and Millennials seeking comfort + style"
    },
    {
        "name": "Vintage Graphic Baby Tee",
        "category": "Tops",
        "description": "90s-inspired graphic baby tee with vintage band/pop culture prints",
        "price": 22.99,
        "features": [
            "Fitted baby tee cut",
            "Vintage graphics",
            "Soft cotton",
            "Cropped style",
            "Multiple designs"
        ],
        "target_market": "Gen Z seeking authentic vintage aesthetic"
    }
]


def get_product_by_index(index: int):
    """Get a product by index from the test collection"""
    if 0 <= index < len(TIKTOK_FASHION_PRODUCTS):
        return TIKTOK_FASHION_PRODUCTS[index]
    return None


def get_all_products():
    """Get all test products"""
    return TIKTOK_FASHION_PRODUCTS

"""
TikTok Content Optimization Agent using Amazon Bedrock
"""

import json
import os
from typing import Dict, Any
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from agent_config import AgentConfig, AGENT_INSTRUCTION

# Load environment variables
load_dotenv()


class TikTokContentAgent:
    """Amazon Bedrock agent for TikTok content optimization"""

    def __init__(self, config: AgentConfig = None):
        """Initialize the agent with AWS Bedrock client"""
        self.config = config or AgentConfig()

        # Initialize Bedrock runtime client
        self.bedrock_runtime = boto3.client(
            service_name='bedrock-runtime',
            region_name=os.getenv('AWS_REGION', self.config.aws_region),
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
        )

    def analyze_product(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze a product and generate TikTok content strategy

        Args:
            product_data: Dictionary containing product information

        Returns:
            Dictionary with viral hooks, hashtags, and content angles
        """
        # Create the prompt for the agent
        prompt = self._create_analysis_prompt(product_data)

        # Call Bedrock API
        try:
            response = self._invoke_bedrock_agent(prompt)
            analysis_result = self._parse_response(response, product_data)
            return analysis_result
        except Exception as e:
            print(f"⚠️  AWS Bedrock not available ({type(e).__name__}), using mock data...")
            return self._get_mock_response(product_data)

    def _create_analysis_prompt(self, product_data: Dict[str, Any]) -> str:
        """Create a detailed prompt for product analysis"""
        prompt = f"""
{AGENT_INSTRUCTION}

Analyze the following product for {self.config.business_name}'s TikTok Shop:

Product Name: {product_data.get('name', 'Unknown')}
Category: {product_data.get('category', 'Fashion')}
Description: {product_data.get('description', 'No description')}
Price: ${product_data.get('price', 'N/A')}
Key Features: {', '.join(product_data.get('features', []))}
Target Market: {product_data.get('target_market', 'General')}

Please provide a comprehensive content strategy in JSON format with the following structure:
{{
    "viral_hooks": [5 compelling 3-second hooks],
    "hashtags": [15-20 relevant hashtags including trending, niche, and branded],
    "content_angles": [5-7 creative content approaches],
    "target_audience": "detailed audience description",
    "recommended_posting_times": [optimal posting times],
    "engagement_strategy": "specific engagement tactics"
}}

Make sure all recommendations are:
- TikTok-native and trend-aware
- Actionable and specific
- Aligned with KrissKross brand
- Designed to drive sales through TikTok Shop
"""
        return prompt

    def _invoke_bedrock_agent(self, prompt: str) -> str:
        """Invoke the Bedrock model"""
        # Prepare the request body for Claude
        request_body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": self.config.max_tokens,
            "temperature": self.config.temperature,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        # Invoke the model
        response = self.bedrock_runtime.invoke_model(
            modelId=self.config.model_id,
            body=json.dumps(request_body)
        )

        # Parse the response
        response_body = json.loads(response['body'].read())
        return response_body['content'][0]['text']

    def _parse_response(self, response: str, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse the agent's response"""
        try:
            # Try to extract JSON from the response
            # The response might contain JSON wrapped in markdown code blocks
            if '```json' in response:
                json_start = response.index('```json') + 7
                json_end = response.rindex('```')
                json_str = response[json_start:json_end].strip()
            elif '```' in response:
                json_start = response.index('```') + 3
                json_end = response.rindex('```')
                json_str = response[json_start:json_end].strip()
            else:
                json_str = response

            parsed_data = json.loads(json_str)

            # Add product info to the result
            parsed_data['product_name'] = product_data.get('name')
            parsed_data['product_category'] = product_data.get('category')

            return parsed_data
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error parsing response: {e}")
            return self._get_mock_response(product_data)

    def _get_mock_response(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback mock response for testing without AWS credentials"""
        return {
            "product_name": product_data.get('name'),
            "product_category": product_data.get('category'),
            "viral_hooks": [
                f"POV: You finally found THE {product_data.get('name')} everyone's talking about 👀",
                f"Wait...this {product_data.get('name')} is only ${product_data.get('price')}?! 😱",
                f"If you don't own this {product_data.get('name')}, you're missing out 🔥",
                f"The {product_data.get('name')} that went VIRAL on TikTok",
                f"I was today years old when I discovered this {product_data.get('name')} ✨"
            ],
            "hashtags": [
                "#TikTokShop",
                "#TikTokMadeMeBuyIt",
                "#KrissKross",
                "#FashionTikTok",
                "#OOTD",
                "#StyleInspo",
                "#FashionHaul",
                "#TrendingNow",
                "#ViralFashion",
                f"#{product_data.get('category', 'Fashion')}",
                "#AmazonFinds",
                "#ShopSmall",
                "#FashionOnABudget",
                "#StylingTips",
                "#WardrobeEssentials",
                "#FashionGoals",
                "#GetTheLook",
                "#InstaFashion",
                "#GRWM",
                "#FashionInspo"
            ],
            "content_angles": [
                f"Unboxing & First Impressions: Authentic reaction to receiving {product_data.get('name')}",
                f"Styling 5 Ways: Show how to style {product_data.get('name')} for different occasions",
                f"Before & After: Transformation video showing outfit with and without the product",
                f"Comparison Video: Compare to similar products (why this one wins)",
                f"Day in the Life: Wear {product_data.get('name')} throughout your day",
                f"Trend Integration: Connect product to current TikTok fashion trends",
                f"Customer Testimonial: Feature real customer reviews and reactions"
            ],
            "target_audience": f"Fashion-forward Gen Z and Millennials (18-35) who actively shop on TikTok, follow fashion trends, seek affordable yet stylish {product_data.get('category', 'fashion')} pieces, and value authenticity and peer recommendations over traditional advertising.",
            "recommended_posting_times": [
                "Tuesday-Thursday: 7-9 AM EST (morning scroll)",
                "Monday-Friday: 12-1 PM EST (lunch break)",
                "Daily: 7-11 PM EST (peak evening engagement)",
                "Weekend: 9-11 AM EST (weekend browsing)"
            ],
            "engagement_strategy": "Post 2-3 times daily mixing product showcases with lifestyle content. Respond to ALL comments within first hour. Use duets/stitches of customer UGC. Create polls asking audience styling preferences. Run flash sales announced only on TikTok. Pin top converting videos. Collaborate with micro-influencers (10k-100k followers) in fashion niche. Create a branded hashtag challenge around the product."
        }

    def format_results(self, analysis: Dict[str, Any]) -> str:
        """Format analysis results for display"""
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║  TikTok Content Strategy - {analysis['product_name']}
╚══════════════════════════════════════════════════════════════╝

📱 VIRAL VIDEO HOOKS (First 3 seconds)
{'─' * 60}
"""
        for i, hook in enumerate(analysis['viral_hooks'], 1):
            output += f"{i}. {hook}\n"

        output += f"""
🏷️  HASHTAG STRATEGY
{'─' * 60}
{' '.join(analysis['hashtags'])}

🎬 CONTENT ANGLES
{'─' * 60}
"""
        for i, angle in enumerate(analysis['content_angles'], 1):
            output += f"{i}. {angle}\n"

        output += f"""
🎯 TARGET AUDIENCE
{'─' * 60}
{analysis['target_audience']}

⏰ OPTIMAL POSTING TIMES
{'─' * 60}
"""
        for time in analysis['recommended_posting_times']:
            output += f"• {time}\n"

        output += f"""
💡 ENGAGEMENT STRATEGY
{'─' * 60}
{analysis['engagement_strategy']}

"""
        return output


if __name__ == "__main__":
    # Example usage
    config = AgentConfig(business_name="KrissKross")
    agent = TikTokContentAgent(config)

    sample_product = {
        "name": "Oversized Vintage Denim Jacket",
        "category": "Outerwear",
        "description": "90s-inspired oversized denim jacket with distressed details",
        "price": 49.99,
        "features": ["Oversized fit", "Vintage wash", "Distressed details", "Button closure"],
        "target_market": "Gen Z fashion enthusiasts"
    }

    print("Analyzing product...")
    result = agent.analyze_product(sample_product)
    print(agent.format_results(result))

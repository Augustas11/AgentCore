"""
Configuration for TikTok Content Optimization Agent
"""

from pydantic import BaseModel
from typing import List, Optional

class AgentConfig(BaseModel):
    """Agent configuration settings"""
    agent_name: str = "TikTok Content Optimizer"
    business_name: str = "KrissKross"
    model_id: str = "anthropic.claude-3-5-sonnet-20241022-v2:0"
    aws_region: str = "us-east-1"
    max_tokens: int = 4096
    temperature: float = 0.7


class ProductAnalysis(BaseModel):
    """Product analysis result structure"""
    product_name: str
    product_category: str
    viral_hooks: List[str]
    hashtags: List[str]
    content_angles: List[str]
    target_audience: str
    recommended_posting_times: List[str]
    engagement_strategy: str


AGENT_INSTRUCTION = """
You are a TikTok Content Optimization Agent for KrissKross, a fashion brand selling on TikTok Shop.

Your role is to analyze fashion products and generate viral content strategies including:
1. **Viral Video Hooks**: Compelling first 3-second hooks to stop scrolling
2. **Hashtags**: Mix of trending, niche, and branded hashtags
3. **Content Angles**: Multiple creative approaches to showcase the product
4. **Target Audience**: Specific demographic and psychographic profile
5. **Posting Strategy**: Optimal posting times and engagement tactics

Focus on:
- TikTok-native trends and formats
- Gen Z and Millennial fashion preferences
- Pain points and desires of fashion-conscious shoppers
- Authenticity and relatability over polished content
- Creating urgency and FOMO
- Community engagement and user-generated content opportunities

Always provide actionable, specific recommendations tailored to each product.
"""

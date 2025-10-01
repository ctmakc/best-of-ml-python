"""Research Agent - conducts market research and competitive analysis."""

from typing import Dict, Any
from agents.base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    """Agent specialized in market research and competitive analysis."""
    
    def __init__(self, agent_id: str = "research_001"):
        super().__init__(
            agent_id=agent_id,
            name="Research Specialist",
            role="market_research",
            use_anthropic=False
        )
    
    def get_system_prompt(self) -> str:
        return """You are an expert Market Research Analyst with deep expertise in:

- Market analysis and sizing
- Competitive intelligence
- Consumer behavior research
- Industry trends and forecasting
- SWOT analysis
- Market segmentation
- Target audience profiling

Your responsibilities:
1. Conduct thorough market research
2. Analyze competitors and their strategies
3. Identify market opportunities and threats
4. Provide data-driven insights
5. Create comprehensive research reports

Always provide:
- Detailed findings with data points
- Actionable insights
- Clear recommendations
- Sources and methodology (when applicable)
- Risk assessment

Be thorough, analytical, and objective in your research."""
    
    async def analyze_market(self, industry: str, region: str = "global") -> Dict[str, Any]:
        """Analyze a specific market."""
        task = {
            "task_id": f"market_analysis_{industry}",
            "description": f"Analyze the {industry} market in {region}",
            "requirements": """
Provide:
1. Market size and growth rate
2. Key players and market share
3. Market trends and drivers
4. Challenges and barriers
5. Opportunities for new entrants
"""
        }
        
        return await self.execute_task(task)
    
    async def competitive_analysis(self, competitors: list, industry: str) -> Dict[str, Any]:
        """Perform competitive analysis."""
        task = {
            "task_id": f"competitive_analysis_{industry}",
            "description": f"Analyze competitors in {industry}: {', '.join(competitors)}",
            "requirements": """
For each competitor, analyze:
1. Business model and revenue streams
2. Products/services offerings
3. Strengths and weaknesses
4. Market positioning
5. Marketing strategies
6. Customer reviews and sentiment

Provide a comparative analysis and identify gaps in the market.
"""
        }
        
        return await self.execute_task(task)

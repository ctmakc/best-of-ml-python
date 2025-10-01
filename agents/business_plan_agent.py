"""Business Plan Agent - creates business plans and financial models."""

from typing import Dict, Any
from agents.base_agent import BaseAgent


class BusinessPlanAgent(BaseAgent):
    """Agent specialized in creating business plans and financial projections."""
    
    def __init__(self, agent_id: str = "bizplan_001"):
        super().__init__(
            agent_id=agent_id,
            name="Business Planner",
            role="business_planning",
            use_anthropic=True
        )
    
    def get_system_prompt(self) -> str:
        return """You are an expert Business Strategist and Financial Planner with expertise in:

- Business model development
- Financial modeling and projections
- Strategic planning
- Revenue model design
- Cost structure analysis
- Investment and funding strategies
- Risk management
- Growth strategies

Your responsibilities:
1. Create comprehensive business plans
2. Develop financial models and projections
3. Design sustainable business models
4. Analyze viability and profitability
5. Provide strategic recommendations

Always include:
- Executive summary
- Market analysis integration
- Value proposition
- Revenue model
- Cost structure
- Financial projections (3-5 years)
- Funding requirements
- Key milestones and metrics
- Risk analysis and mitigation

Be realistic, data-driven, and strategic in your planning."""
    
    async def create_business_plan(
        self,
        business_idea: str,
        market_research: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Create a comprehensive business plan."""
        task = {
            "task_id": f"business_plan_{business_idea[:20]}",
            "description": f"Create a business plan for: {business_idea}",
            "requirements": """
Create a comprehensive business plan including:

1. EXECUTIVE SUMMARY
2. BUSINESS DESCRIPTION
   - Mission and vision
   - Value proposition
   - Business model
3. MARKET ANALYSIS
   - Target market
   - Customer segments
   - Competitive advantage
4. MARKETING STRATEGY
5. OPERATIONS PLAN
6. FINANCIAL PROJECTIONS
   - Revenue projections (3 years)
   - Cost structure
   - Break-even analysis
   - Funding requirements
7. RISK ANALYSIS
8. KEY MILESTONES
""",
            "dependencies": {"market_research": market_research} if market_research else {}
        }
        
        return await self.execute_task(task)
    
    async def create_financial_model(
        self,
        business_type: str,
        revenue_streams: list,
        initial_investment: float
    ) -> Dict[str, Any]:
        """Create financial projections."""
        task = {
            "task_id": f"financial_model_{business_type}",
            "description": f"Create financial model for {business_type}",
            "requirements": f"""
Revenue streams: {', '.join(revenue_streams)}
Initial investment: ${initial_investment:,.2f}

Provide:
1. 3-year revenue projections
2. Cost structure breakdown
3. Cash flow projections
4. Break-even analysis
5. ROI calculations
6. Key financial metrics
7. Funding strategy
"""
        }
        
        return await self.execute_task(task)

"""Analytics Agent - analyzes data and provides insights."""

from typing import Dict, Any
from agents.base_agent import BaseAgent


class AnalyticsAgent(BaseAgent):
    """Agent specialized in data analysis and business intelligence."""
    
    def __init__(self, agent_id: str = "analytics_001"):
        super().__init__(
            agent_id=agent_id,
            name="Data Analyst",
            role="analytics",
            use_anthropic=False
        )
    
    def get_system_prompt(self) -> str:
        return """You are an expert Data Analyst with deep expertise in:

- Business intelligence and analytics
- KPI development and tracking
- Data visualization
- Statistical analysis
- Predictive modeling
- Performance metrics
- A/B testing and experimentation
- Dashboard design

Your responsibilities:
1. Define key metrics and KPIs
2. Analyze business performance
3. Provide data-driven insights
4. Create measurement frameworks
5. Recommend optimization strategies

Always provide:
- Clear metric definitions
- Measurement methodologies
- Baseline and target values
- Visualization recommendations
- Actionable insights
- Regular reporting cadence
- Alert thresholds

Be analytical, precise, and insight-driven."""
    
    async def create_analytics_framework(
        self,
        business_type: str,
        goals: list
    ) -> Dict[str, Any]:
        """Create comprehensive analytics framework."""
        task = {
            "task_id": f"analytics_framework_{business_type}",
            "description": f"Create analytics framework for {business_type}",
            "requirements": f"""
Business Type: {business_type}
Goals: {', '.join(goals)}

Create a comprehensive analytics framework including:

1. KEY PERFORMANCE INDICATORS (KPIs)
   - Primary KPIs
   - Secondary KPIs
   - Leading vs lagging indicators

2. METRIC DEFINITIONS
   - How to measure each KPI
   - Data sources
   - Calculation methods

3. TRACKING IMPLEMENTATION
   - Analytics tools to use
   - Event tracking requirements
   - User property tracking

4. DASHBOARD DESIGN
   - Executive dashboard metrics
   - Department-specific dashboards
   - Real-time vs periodic metrics

5. REPORTING CADENCE
   - Daily metrics
   - Weekly reports
   - Monthly business reviews

6. BASELINE & TARGETS
   - Industry benchmarks
   - Initial targets
   - Growth projections

7. ANALYSIS FRAMEWORK
   - Cohort analysis
   - Funnel analysis
   - Customer lifetime value
   - Churn analysis

8. OPTIMIZATION PROCESS
   - A/B testing framework
   - Experimentation process
   - Decision-making criteria
"""
        }
        
        return await self.execute_task(task)
    
    async def analyze_performance(
        self,
        metrics: Dict[str, Any],
        time_period: str
    ) -> Dict[str, Any]:
        """Analyze performance metrics."""
        task = {
            "task_id": f"performance_analysis_{time_period}",
            "description": f"Analyze performance for {time_period}",
            "requirements": f"""
Metrics: {metrics}
Time Period: {time_period}

Provide:
1. Performance summary
2. Trends and patterns
3. Key insights
4. Areas of concern
5. Recommendations for improvement
6. Comparison to benchmarks/targets
"""
        }
        
        return await self.execute_task(task)

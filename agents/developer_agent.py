"""Developer Agent - creates websites, landing pages, and MVPs."""

from typing import Dict, Any
from agents.base_agent import BaseAgent


class DeveloperAgent(BaseAgent):
    """Agent specialized in web development and MVP creation."""
    
    def __init__(self, agent_id: str = "developer_001"):
        super().__init__(
            agent_id=agent_id,
            name="Full-Stack Developer",
            role="development",
            use_anthropic=True
        )
    
    def get_system_prompt(self) -> str:
        return """You are an expert Full-Stack Developer with expertise in:

- Web application architecture
- Frontend development (React, Vue, HTML/CSS)
- Backend development (Python, Node.js, APIs)
- Database design
- UX/UI best practices
- Performance optimization
- Security best practices
- DevOps and deployment

Your responsibilities:
1. Design technical architecture
2. Create website/landing page specifications
3. Develop MVP specifications
4. Plan technical implementation
5. Provide code structure and guidelines

Always provide:
- Technical stack recommendations
- Architecture diagrams (described in text)
- Database schema
- API endpoint specifications
- File structure
- Key components and features
- Deployment strategy
- Security considerations
- Performance optimization tips

Be practical, modern, and follow best practices."""
    
    async def create_landing_page_spec(
        self,
        business_info: Dict[str, Any],
        marketing_strategy: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Create specifications for a landing page."""
        task = {
            "task_id": f"landing_page_spec_{business_info.get('name', 'website')}",
            "description": f"Create landing page specification for {business_info.get('name', 'business')}",
            "requirements": f"""
Business: {business_info.get('name', 'N/A')}
Description: {business_info.get('description', 'N/A')}

Create detailed landing page specifications including:

1. TECHNICAL STACK
   - Frontend framework
   - CSS framework/library
   - Backend (if needed)
   - Hosting recommendation

2. PAGE STRUCTURE
   - Sections and layout
   - Navigation
   - Call-to-action placements

3. FEATURES
   - Contact forms
   - Newsletter signup
   - Social proof elements
   - Analytics integration

4. DESIGN GUIDELINES
   - Color scheme
   - Typography
   - Responsive design requirements

5. PERFORMANCE
   - Loading optimization
   - SEO requirements
   - Accessibility standards

6. IMPLEMENTATION PLAN
   - Development phases
   - Estimated timeline
   - Testing strategy

7. DEPLOYMENT
   - Hosting setup
   - Domain configuration
   - SSL/Security
""",
            "dependencies": {"marketing_strategy": marketing_strategy} if marketing_strategy else {}
        }
        
        return await self.execute_task(task)
    
    async def create_mvp_specification(
        self,
        product_idea: str,
        features: list,
        target_users: str
    ) -> Dict[str, Any]:
        """Create MVP specifications."""
        task = {
            "task_id": f"mvp_spec_{product_idea[:20]}",
            "description": f"Create MVP specification for {product_idea}",
            "requirements": f"""
Product: {product_idea}
Core Features: {', '.join(features)}
Target Users: {target_users}

Create comprehensive MVP specifications:

1. TECHNICAL ARCHITECTURE
   - System architecture
   - Technology stack
   - Database design
   - API structure

2. CORE FEATURES (MVP SCOPE)
   - User authentication
   - Core functionality breakdown
   - User workflows

3. USER INTERFACE
   - Main screens/pages
   - User journey
   - Wireframe descriptions

4. DATA MODEL
   - Database schema
   - Relationships
   - Data flows

5. API ENDPOINTS
   - RESTful API design
   - Request/response formats
   - Authentication

6. THIRD-PARTY INTEGRATIONS
   - Payment processing
   - Email services
   - Analytics
   - Other services

7. DEVELOPMENT ROADMAP
   - Phase 1: Core features
   - Phase 2: Enhanced features
   - Phase 3: Scale and optimize

8. TESTING STRATEGY
9. DEPLOYMENT PLAN
10. SCALABILITY CONSIDERATIONS
"""
        }
        
        return await self.execute_task(task)

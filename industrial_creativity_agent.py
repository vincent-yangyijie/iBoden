"""
Industrial Combinatorial Creativity Agent

Specialized extension of the combinatorial creativity framework for:
- 高端制造 (High-end Manufacturing)
- 科研与开发业务 (Research & Development)

Adapted for industrial innovation challenges including:
- 智能制造技术创新 (Smart Manufacturing Technology)
- 数字化转型 (Digital Transformation)
- 供应链优化 (Supply Chain Optimization)
- 产品质量提升 (Quality Improvement)
- 生产效率优化 (Production Efficiency)
"""

from combinatorial_creativity_agent import (
    CombinatorialCreativityAgent,
    IdeaExtractor,
    InnovationIdea,
    GeneralizationLevelRetriever,
    CombinatorialGenerator
)
from typing import Dict, List, Any
import re

class ManufacturingIdeaExtractor(IdeaExtractor):
    """Specialized extractor for manufacturing research papers and patents"""

    def extract_innovation_from_manufacturing_content(self, content: str, title: str,
                                                     content_type: str = "research_paper") -> InnovationIdea:
        """
        Extract ideas from manufacturing-specific content
        content_type: 'research_paper', 'patent', 'technical_report', 'industry_standard'
        """
        if content_type == "patent":
            return self._extract_from_patent(content, title)
        elif content_type == "technical_report":
            return self._extract_from_technical_report(content, title)
        else:
            return self.extract_innovation_from_paper(content, title)

    def _extract_from_patent(self, patent_text: str, title: str) -> InnovationIdea:
        """Extract innovation from patent documents"""
        # Patents have structured format with claims, description, etc.

        # Extract problem (background art limitations)
        problem = self._extract_patent_problem(patent_text)

        # Extract novel aspects (claims)
        insight = self._extract_patent_insight(patent_text)

        # Extract solution mechanism
        mechanism = self._extract_patent_mechanism(patent_text)

        # Create manufacturing-specific generalization levels
        gen_levels = self._create_manufacturing_generalization_levels(problem, mechanism, insight)

        return InnovationIdea(
            name=f"Patent: {title}",
            original_problem=problem,
            problem_structure=self._structure_manufacturing_problem(problem),
            novel_insight=insight,
            generalization_levels=gen_levels,
            universal_principle=self._extract_manufacturing_principle(gen_levels),
            key_mechanism=mechanism,
            domain_agnostic_reframing=self._create_manufacturing_reframing(problem, mechanism),
            design_rationale=self._extract_manufacturing_rationale(patent_text),
            key_tradeoffs=self._extract_manufacturing_tradeoffs(patent_text)
        )

    def _extract_patent_problem(self, text: str) -> str:
        """Extract problem from patent background section"""
        patterns = [
            r'(?:background|field).*?(?:problem|limitation|disadvantage).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:however|but|while).*?(?:conventional|traditional|existing).*?(?:methods?|systems?).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:need|required).*?(?:improved?|better).*?[:;]\s*(.*?)(?:\n|$)'
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        return "Manufacturing efficiency and quality limitations requiring innovative solutions"

    def _extract_patent_insight(self, text: str) -> str:
        """Extract novel insight from patent claims/summary"""
        patterns = [
            r'(?:invention|disclosure).*?(?:provides?|offers?|achieves?).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:novel|unique|innovative).*?(?:aspect|feature|approach).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:advantage|benefit).*?(?:over|compared).*?(?:prior|conventional).*?[:;]\s*(.*?)(?:\n|$)'
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        return "Novel integration of manufacturing processes and control systems"

    def _extract_patent_mechanism(self, text: str) -> str:
        """Extract technical mechanism from patent description"""
        patterns = [
            r'(?:method|system|apparatus).*?(?:compris|includes?|having).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:implementation|embodiment).*?[:;]\s*(.*?)(?:\n|$)',
            r'(?:process|technique).*?(?:wherein|whereby).*?[:;]\s*(.*?)(?:\n|$)'
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        return "Integrated manufacturing control and optimization system"

    def _create_manufacturing_generalization_levels(self, problem: str, mechanism: str, insight: str) -> Dict[str, str]:
        """Create manufacturing-specific generalization levels"""

        # L1: Specific manufacturing implementation
        l1 = f"Implementing {mechanism} in manufacturing production environments to address {problem}"

        # L2: Manufacturing domain principles
        l2 = f"Using {insight} to optimize industrial production processes and quality control"

        # L3: Cross-industry manufacturing applications
        l3 = f"Applying integrated control and optimization principles across different manufacturing sectors"

        # L4: Universal manufacturing principles (most abstract)
        l4 = "Industrial manufacturing excellence emerges from systematic integration of digital control, process optimization, and quality management"

        return {
            "L1": l1,
            "L2": l2,
            "L3": l3,
            "L4": l4
        }

    def _structure_manufacturing_problem(self, problem: str) -> str:
        """Structure problems for manufacturing context"""
        return f"The manufacturing problem is framed as {problem}, requiring integrated technological and process innovations."

    def _extract_manufacturing_principle(self, gen_levels: Dict[str, str]) -> str:
        """Extract universal manufacturing principle"""
        return gen_levels["L4"]

    def _create_manufacturing_reframing(self, problem: str, mechanism: str) -> str:
        """Create domain-agnostic manufacturing reframing"""
        return f"An industrial system that integrates {mechanism} to overcome {problem}"

    def _extract_manufacturing_rationale(self, text: str) -> List[str]:
        """Extract manufacturing-specific rationale"""
        manufacturing_rationale = [
            "Integrates advanced control systems with traditional manufacturing processes",
            "Provides real-time optimization capabilities for production efficiency",
            "Ensures consistent quality standards while maximizing throughput",
            "Enables predictive maintenance and reduced downtime"
        ]
        return manufacturing_rationale[:4]

    def _extract_manufacturing_tradeoffs(self, text: str) -> List[str]:
        """Extract manufacturing-specific tradeoffs"""
        manufacturing_tradeoffs = [
            "Implementation complexity vs. Operational benefits: Advanced systems require significant upfront investment but provide long-term efficiency gains",
            "System flexibility vs. Optimization depth: Specialized solutions offer better performance but limit adaptability to changing production requirements"
        ]
        return manufacturing_tradeoffs[:2]

    def _extract_from_technical_report(self, report_text: str, title: str) -> InnovationIdea:
        """Extract innovation from technical reports"""
        # Technical reports are similar to research papers but more applied
        return self.extract_innovation_from_paper(report_text, title + " (Technical Report)")

class ManufacturingDomainRetriever(GeneralizationLevelRetriever):
    """Specialized retriever for manufacturing knowledge"""

    def __init__(self):
        super().__init__()
        self._initialize_manufacturing_knowledge_base()

    def _initialize_manufacturing_knowledge_base(self):
        """Initialize with key manufacturing innovations"""
        manufacturing_innovations = [
            {
                "title": "Industry 4.0 Integrated Manufacturing Systems",
                "problem": "Traditional manufacturing lacks real-time optimization and predictive capabilities",
                "insight": "Integration of IoT sensors, AI analytics, and cyber-physical systems enables autonomous manufacturing",
                "mechanism": "CPS (Cyber-Physical Systems) with edge computing and cloud-based optimization"
            },
            {
                "title": "Digital Twin Technology",
                "problem": "Limited visibility into manufacturing processes hinders optimization",
                "insight": "Virtual representations of physical systems enable simulation-based optimization",
                "mechanism": "Real-time data synchronization between physical and virtual manufacturing systems"
            },
            {
                "title": "Smart Supply Chain Integration",
                "problem": "Fragmented supply chains reduce efficiency and responsiveness",
                "insight": "End-to-end visibility and AI-driven decision making transform supply chain performance",
                "mechanism": "Blockchain-enabled traceability with AI demand forecasting and automated procurement"
            },
            {
                "title": "Advanced Quality Control Systems",
                "problem": "Traditional quality inspection methods are slow and inconsistent",
                "insight": "Computer vision and machine learning provide continuous, objective quality assessment",
                "mechanism": "Multi-sensor data fusion with deep learning-based defect detection and classification"
            }
        ]

        extractor = ManufacturingIdeaExtractor()
        for innovation in manufacturing_innovations:
            content = f"""
            {innovation['problem']}
            {innovation['insight']}
            {innovation['mechanism']}
            """
            idea = extractor.extract_innovation_from_manufacturing_content(
                content, innovation['title'], "technical_report")
            self.add_idea(idea)

class IndustrialCombinatorialCreativityAgent(CombinatorialCreativityAgent):
    """Specialized agent for industrial manufacturing innovation"""

    def __init__(self):
        super().__init__()
        # Override with manufacturing-specific components
        self.idea_extractor = ManufacturingIdeaExtractor()
        self.retriever = ManufacturingDomainRetriever()

        # Initialize with manufacturing knowledge
        # (Retriever already initialized in its constructor)

    def generate_manufacturing_innovations(self, manufacturing_problem: str) -> Dict[str, Any]:
        """
        Generate innovative solutions for manufacturing challenges

        Args:
            manufacturing_problem: Description of the manufacturing problem/challenge
        """
        # Use parent class functionality but with manufacturing context
        result = self.generate_creative_ideas(manufacturing_problem)

        # Add manufacturing-specific metadata
        result["metadata"].update({
            "domain": "Industrial Manufacturing",
            "application_areas": [
                "智能制造技术创新 (Smart Manufacturing Technology)",
                "数字化转型 (Digital Transformation)",
                "供应链优化 (Supply Chain Optimization)",
                "产品质量提升 (Quality Improvement)",
                "生产效率优化 (Production Efficiency)"
            ],
            "innovation_types": [
                "工艺优化 (Process Optimization)",
                "设备智能化 (Equipment Intelligence)",
                "质量控制创新 (Quality Control Innovation)",
                "供应链数字化 (Supply Chain Digitalization)",
                "能源效率提升 (Energy Efficiency Improvement)"
            ]
        })

        return result

    def _analyze_manufacturing_problem(self, problem: str) -> Dict[str, str]:
        """Analyze problems in manufacturing context"""
        analysis = {
            "original_problem": problem,
            "manufacturing_context": self._identify_manufacturing_context(problem),
            "technical_challenge": self._identify_technical_challenge(problem),
            "business_impact": self._assess_business_impact(problem),
            "innovation_opportunity": self._identify_innovation_opportunity(problem),
            "generalization_level": "L2 - Manufacturing domain principles"
        }
        return analysis

    def _identify_manufacturing_context(self, problem: str) -> str:
        """Identify the manufacturing sub-domain"""
        contexts = {
            "quality": "质量控制与检测 (Quality Control & Inspection)",
            "efficiency": "生产效率优化 (Production Efficiency)",
            "supply": "供应链管理 (Supply Chain Management)",
            "equipment": "智能装备 (Smart Equipment)",
            "process": "工艺创新 (Process Innovation)",
            "maintenance": "预测性维护 (Predictive Maintenance)"
        }

        for key, context in contexts.items():
            if key.lower() in problem.lower():
                return context

        return "综合制造优化 (Integrated Manufacturing Optimization)"

    def _identify_technical_challenge(self, problem: str) -> str:
        """Identify the core technical challenge"""
        return "Integration of advanced technologies with traditional manufacturing systems"

    def _assess_business_impact(self, problem: str) -> str:
        """Assess potential business impact"""
        return "Significant improvement in operational efficiency, product quality, and production costs"

    def _identify_innovation_opportunity(self, problem: str) -> str:
        """Identify innovation opportunities"""
        return "Opportunity to combine emerging technologies with established manufacturing processes"

def main():
    """Demonstrate industrial combinatorial creativity agent"""
    print("🏭 Industrial Combinatorial Creativity Agent")
    print("=" * 55)
    print("🏭 高端制造科研开发创新解决方案生成器")
    print()

    agent = IndustrialCombinatorialCreativityAgent()

    # Manufacturing innovation challenges
    manufacturing_problems = [
        """
        智能制造车间生产效率低下，设备停机时间长，
        无法实现实时优化和预测性维护
        """,
        """
        供应链数字化程度不足，供应商信息不透明，
        导致原材料供应不稳定和库存管理困难
        """,
        """
        产品质量控制依赖人工检测，检测效率低且一致性差，
        如何实现自动化、智能化质量管控体系
        """
    ]

    for i, problem in enumerate(manufacturing_problems, 1):
        print(f"\n🔧 制造挑战 {i}:")
        print("-" * 40)

        # Generate manufacturing innovations
        result = agent.generate_manufacturing_innovations(problem)

        print("📋 问题分析 (Problem Analysis):")
        for key, value in result["problem_analysis"].items():
            print(f"   {key}: {value}")
        print()

        print(f"🔍 已检索相关创新: {result['retrieved_innovations']} 项")

        print("\n💡 生成创新解决方案 (Generated Innovative Solutions):")
        for j, idea in enumerate(result["generated_ideas"], 1):
            print(f"\n   --- 方案 {j} ---")
            print(f"   问题结构: {idea['problem_structure']}")
            print(f"   新颖洞察: {idea['novel_insight']}")
            print(f"   关键机制: {idea['key_mechanism']}")
            print(f"   通用原则: {idea['universal_principle']}")
            print("   设计原理:")
            for rationale in idea["design_rationale"]:
                print(f"     • {rationale}")
            print(f"   组合组件数量: {len(idea['source_components'])} 个")

        print("\n📊 应用领域:")
        for area in result["metadata"]["application_areas"][:3]:
            print(f"   • {area}")

        print("\n" + "=" * 80)

def test_manufacturing_idea_extraction():
    """Test manufacturing-specific idea extraction"""
    extractor = ManufacturingIdeaExtractor()

    # Sample patent content
    patent_content = """
    BACKGROUND: Traditional manufacturing control systems lack real-time optimization
    and predictive capabilities, leading to inefficient production processes.

    SUMMARY: The present invention provides an integrated manufacturing control system
    that combines IoT sensors, edge computing, and cloud-based AI optimization.

    CLAIMS: 1. A system comprising sensors for real-time data collection,
    edge processors for initial optimization, and cloud AI for predictive control.
    """

    idea = extractor.extract_innovation_from_manufacturing_content(
        patent_content, "Integrated Manufacturing Control System", "patent")

    print("🎯 专利创意提取测试:")
    print(f"名称: {idea.name}")
    print(f"核心问题: {idea.original_problem}")
    print(f"新颖洞察: {idea.novel_insight}")
    print(f"关键机制: {idea.key_mechanism}")
    print("泛化层级:")
    for level, content in idea.generalization_levels.items():
        print(f"  {level}: {content}")

if __name__ == "__main__":
    test_manufacturing_idea_extraction()
    print("\n" + "=" * 80)
    main()

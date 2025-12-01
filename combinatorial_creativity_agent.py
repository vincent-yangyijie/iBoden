"""
Combinatorial Creativity Agent Framework

This implements the framework described in:
"LLMS CAN REALIZE COMBINATORIAL CREATIVITY: GENERATING CREATIVE IDEAS VIA LLMS FOR SCIENTIFIC RESEARCH"

The agent combines existing concepts in novel ways using:
1. Knowledge preparation (idea extraction and retrieval)
2. Combinatorial process (component analysis and integration)
"""

import json
import numpy as np
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import re

@dataclass
class InnovationIdea:
    """Represents an innovation in the semi-structured format"""
    name: str
    original_problem: str
    problem_structure: str
    novel_insight: str
    generalization_levels: Dict[str, str]
    universal_principle: str
    key_mechanism: str
    domain_agnostic_reframing: str
    design_rationale: List[str]
    key_tradeoffs: List[str]

class IdeaExtractor:
    """Extracts ideas from scientific papers and formats them"""

    def extract_innovation_from_paper(self, paper_text: str, paper_title: str) -> InnovationIdea:
        """
        Extract an innovation idea from a scientific paper text.
        This would normally use an LLM, but we'll implement a basic version.
        """
        # Extract key components from paper
        title = paper_title
        problem = self._extract_problem(paper_text)
        insight = self._extract_insight(paper_text)
        mechanism = self._extract_mechanism(paper_text)

        # Create generalization levels
        gen_levels = self._create_generalization_levels(problem, mechanism, insight)

        return InnovationIdea(
            name=f"Innovation from {title}",
            original_problem=problem,
            problem_structure=self._structure_problem(problem),
            novel_insight=insight,
            generalization_levels=gen_levels,
            universal_principle=self._extract_principle(gen_levels),
            key_mechanism=mechanism,
            domain_agnostic_reframing=self._create_reframing(problem, mechanism),
            design_rationale=self._extract_rationale(paper_text),
            key_tradeoffs=self._extract_tradeoffs(paper_text)
        )

    def _extract_problem(self, text: str) -> str:
        """Extract the problem statement from paper text"""
        # Look for problem-related keywords
        problem_patterns = [
            r'(?:problem|challenge|issue).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:we address|we solve|we propose).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:however|but|while).*?(?:lack|limited|cannot).*?[:;]\s*(.*?)(?:\n|\.)'
        ]

        for pattern in problem_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        # Return first paragraph as fallback
        paragraphs = text.split('\n\n')[:5]
        for para in paragraphs:
            if len(para.strip()) > 50:
                return para.strip()[:200] + "..."

        return "Complex problem requiring novel solution"

    def _extract_insight(self, text: str) -> str:
        """Extract novel insight from paper"""
        insight_patterns = [
            r'(?:novel|key|main|core).*?(?:insight|idea|contribution).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:we show|we demonstrate|we find).*?(?:that).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:unlike|different|contrast).*?(?:previous|existing).*?(?:work|methods).*?[:;]\s*(.*?)(?:\n|\.)'
        ]

        for pattern in insight_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        return "Novel combination of existing approaches"

    def _extract_mechanism(self, text: str) -> str:
        """Extract the key mechanism/technical approach"""
        mechanism_patterns = [
            r'(?:method|approach|algorithm|framework|system).*?[:;]\s*(.*?)(?:\n|\.|\n)',
            r'(?:we use|we apply|we implement).*?(?:a|an|the).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:technique|procedure|process).*?[:;]\s*(.*?)(?:\n|\.)'
        ]

        for pattern in mechanism_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(1).strip()

        return "Systematic combination and refinement process"

    def _create_generalization_levels(self, problem: str, mechanism: str, insight: str) -> Dict[str, str]:
        """Create the four levels of generalization (L1-L4)"""
        # L1: Domain-specific implementation
        l1 = f"Applying {mechanism} to address {problem}"

        # L2: Domain-specific principles
        l2 = f"Using {insight} to solve problems requiring coordination of multiple components"

        # L3: Cross-domain application
        l3 = f"Combining disparate approaches through structured analysis and parallel processing"

        # L4: Universal principles (most abstract)
        l4 = "Complex problem-solving emerges from systematic combination and recombination of existing concepts"

        return {
            "L1": l1,
            "L2": l2,
            "L3": l3,
            "L4": l4
        }

    def _structure_problem(self, problem: str) -> str:
        """Provide structured framing of the problem"""
        return f"The problem is framed as {problem}, requiring innovative integration of multiple approaches."

    def _extract_principle(self, gen_levels: Dict[str, str]) -> str:
        """Extract universal principle from generalization levels"""
        return gen_levels["L4"]

    def _create_reframing(self, problem: str, mechanism: str) -> str:
        """Create domain-agnostic reframing"""
        return f"A system that adapts {mechanism} to solve {problem}"

    def _extract_rationale(self, text: str) -> List[str]:
        """Extract design rationale points"""
        rationale_patterns = [
            r'(?:because|since|as).*?(?:it|we).*?(?:can|provides?|enables).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:therefore|thus|hence).*?(?:we).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:advantage|benefit).*?[:;]\s*(.*?)(?:\n|\.)'
        ]

        rationale_points = []
        for pattern in rationale_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            rationale_points.extend(matches[:2])  # Limit to 2 per pattern

        if not rationale_points:
            rationale_points = [
                "Combining multiple approaches provides complementary benefits",
                "Systematic analysis enables discovery of novel connections"
            ]

        return rationale_points[:4]  # Limit to 4 points

    def _extract_tradeoffs(self, text: str) -> List[str]:
        """Extract key tradeoffs"""
        tradeoff_patterns = [
            r'(?:however|but|while|although).*?(?:tradeoff|balance|cost|overhead).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:balance|trade).*?(?:between).*?[:;]\s*(.*?)(?:\n|\.)',
            r'(?:versus|vs).*?[:;]\s*(.*?)(?:\n|\.)'
        ]

        tradeoffs = []
        for pattern in tradeoff_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            tradeoffs.extend(matches)

        if not tradeoffs:
            tradeoffs = [
                "Complexity vs. Effectiveness: More sophisticated combinations may require additional resources",
                "Novelty vs. Feasibility: Highly novel approaches may be harder to implement"
            ]

        return tradeoffs[:2]

class GeneralizationLevelRetriever:
    """Retrieves ideas using generalization-level matching"""

    def __init__(self):
        self.idea_database: List[InnovationIdea] = []

    def add_idea(self, idea: InnovationIdea):
        """Add an idea to the database"""
        self.idea_database.append(idea)

    def retrieve_similar_ideas(self, query_problem: str, level: str) -> List[InnovationIdea]:
        """
        Retrieve ideas similar at a specific generalization level.
        In practice, this would use embeddings and similarity search.
        """
        # Simple keyword-based retrieval for now
        relevant_ideas = []
        query_words = set(query_problem.lower().split())

        for idea in self.idea_database:
            level_text = idea.generalization_levels.get(level, "").lower()
            level_words = set(level_text.split())

            # Calculate simple word overlap similarity
            if len(query_words.intersection(level_words)) > 0:
                relevant_ideas.append(idea)

        return relevant_ideas[:5]  # Return top 5 matches

class CombinatorialGenerator:
    """Generates new ideas through combinatorial creativity"""

    def __init__(self):
        self.idea_extractor = IdeaExtractor()

    def generate_combinatorial_ideas(self, problem_description: str,
                                    retrieved_ideas: List[InnovationIdea]) -> List[Dict[str, Any]]:
        """
        Generate new ideas by combining components from retrieved innovations
        """
        generated_ideas = []

        # Stage 1: Parallel processing across generalization levels
        level_components = {}
        for level in ["L1", "L2", "L3", "L4"]:
            level_components[level] = []
            for idea in retrieved_ideas:
                components = self._decompose_idea(idea, level)
                level_components[level].extend(components)

        # Stage 2: Integration and synthesis
        for combination in self._generate_combinations(level_components):
            new_idea = self._synthesize_idea(problem_description, combination)
            generated_ideas.append(new_idea)

        return generated_ideas[:3]  # Return top 3 ideas

    def _decompose_idea(self, idea: InnovationIdea, level: str) -> List[Dict[str, str]]:
        """Break down an idea into recombinable components"""
        components = []

        # Extract different aspects as components
        insight_component = {
            "type": "insight",
            "content": idea.novel_insight,
            "level": level,
            "source": idea.name
        }

        mechanism_component = {
            "type": "mechanism",
            "content": idea.key_mechanism,
            "level": level,
            "source": idea.name
        }

        principle_component = {
            "type": "principle",
            "content": idea.universal_principle,
            "level": level,
            "source": idea.name
        }

        components.extend([insight_component, mechanism_component, principle_component])
        return components

    def _generate_combinations(self, level_components: Dict[str, List[Dict]]) -> List[List[Dict]]:
        """Generate meaningful combinations of components"""
        combinations = []

        # Create combinations by mixing components from different levels
        for l1_comp in level_components.get("L1", []):
            for l2_comp in level_components.get("L2", []):
                for l3_comp in level_components.get("L3", []):
                    # Avoid same-source components to ensure diversity
                    if (l1_comp["source"] != l2_comp["source"] and
                        l2_comp["source"] != l3_comp["source"] and
                        l1_comp["source"] != l3_comp["source"]):
                        combinations.append([l1_comp, l2_comp, l3_comp])

        return combinations[:10]  # Limit combinations

    def _synthesize_idea(self, problem: str, components: List[Dict]) -> Dict[str, Any]:
        """Synthesize a new idea from component combination"""
        # Combine insights from different components
        combined_insight = " + ".join([comp["content"][:50] + "..." for comp in components])

        # Create mechanism by integrating different approaches
        mechanisms = [comp["content"] for comp in components if comp["type"] == "mechanism"]
        combined_mechanism = " ".join(mechanisms[:2])  # Combine first two mechanisms

        # Generate design rationale
        rationale = [
            f"Combining {components[0]['type']} from {components[0]['source']} with {components[1]['type']} from {components[1]['source']}",
            f"Integrating {components[2]['content'][:30]}... to address scalability concerns",
            "This hybrid approach leverages complementary strengths while mitigating individual weaknesses"
        ]

        return {
            "problem_structure": f"The problem is framed as {problem}, requiring integrated solutions from multiple domains.",
            "design_rationale": rationale,
            "universal_principle": f"Complex challenges can be addressed through systematic combination of {', '.join([comp['type'] for comp in components])}",
            "key_mechanism": combined_mechanism if combined_mechanism else "Integrated multi-component approach",
            "novel_insight": f"By combining {combined_insight}, we achieve enhanced problem-solving capabilities",
            "source_components": components
        }

class CombinatorialCreativityAgent:
    """Main agent that orchestrates the creative process"""

    def __init__(self):
        self.idea_extractor = IdeaExtractor()
        self.retriever = GeneralizationLevelRetriever()
        self.generator = CombinatorialGenerator()

        # Initialize with knowledge base (in practice, this would be populated from papers)
        self._initialize_knowledge_base()

    def _initialize_knowledge_base(self):
        """Initialize the retriever with some example ideas"""
        # Add example ideas based on the paper itself
        paper_content = """
        This paper presents a framework for enhancing combinatorial creativity using Large Language Models.
        The problem is that existing approaches often lack grounding in established theories of computational creativity.
        We show that LLMs can effectively realize combinatorial creativity when guided by appropriate theoretical frameworks.
        Our method uses a generalization-level retrieval system and structured combinatorial process.
        """

        example_idea = self.idea_extractor.extract_innovation_from_paper(
            paper_content, "LLM Combinatorial Creativity Framework")
        self.retriever.add_idea(example_idea)

    def generate_creative_ideas(self, problem_description: str) -> Dict[str, Any]:
        """
        Main method to generate creative ideas for a given problem
        """
        # Step 1: Analyze problem and extract structure
        problem_structure = self._analyze_problem(problem_description)

        # Step 2: Retrieve relevant innovations at each level
        retrieved_ideas = {}
        for level in ["L1", "L2", "L3", "L4"]:
            retrieved_ideas[level] = self.retriever.retrieve_similar_ideas(problem_description, level)

        # Step 3: Generate combinatorial ideas
        all_retrieved = [idea for level_ideas in retrieved_ideas.values() for idea in level_ideas]
        combinatorial_ideas = self.generator.generate_combinatorial_ideas(problem_description, all_retrieved)

        return {
            "problem_analysis": problem_structure,
            "retrieved_innovations": len(all_retrieved),
            "generated_ideas": combinatorial_ideas,
            "metadata": {
                "framework": "Combinatorial Creativity Agent",
                "approach": "Generalization-level retrieval with systematic recombination",
                "novelty_mechanism": "Cross-domain concept combination with structured analysis"
            }
        }

    def _analyze_problem(self, problem: str) -> Dict[str, str]:
        """Analyze and structure the input problem"""
        return {
            "original_problem": problem,
            "framing": f"The problem is structured as {problem.strip()[:100]}...",
            "analysis_perspective": "Technical implementation requiring innovative solution architecture",
            "core_challenge": "Integration of multiple approaches to achieve superior results",
            "generalization_level": "L3 - Cross-domain application of established techniques"
        }

def main():
    """Example usage of the combinatorial creativity agent"""
    agent = CombinatorialCreativityAgent()

    # Example problem
    problem = """
    How can we improve the efficiency of large language model training
    while maintaining model quality and reducing computational costs?
    """

    print("🤖 Combinatorial Creativity Agent")
    print("=" * 50)

    # Generate ideas
    result = agent.generate_creative_ideas(problem)

    print("📝 Problem Analysis:")
    for key, value in result["problem_analysis"].items():
        print(f"  {key}: {value}")

    print(f"\n🔍 Retrieved {result['retrieved_innovations']} relevant innovations")

    print("\n💡 Generated Creative Ideas:")
    for i, idea in enumerate(result["generated_ideas"], 1):
        print(f"\n--- Idea {i} ---")
        print(f"Problem Structure: {idea['problem_structure']}")
        print(f"Novel Insight: {idea['novel_insight']}")
        print(f"Key Mechanism: {idea['key_mechanism']}")
        print(f"Universal Principle: {idea['universal_principle']}")
        print("Design Rationale:")
        for rationale in idea["design_rationale"]:
            print(f"  • {rationale}")
        print(f"Source Components: {len(idea['source_components'])} components combined")

    print("\n⚙️  Framework Metadata:")
    for key, value in result["metadata"].items():
        print(f"  {key}: {value}")

if __name__ == "__main__":
    main()

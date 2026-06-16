"""
LineageMapper: Maps AI problems to their appropriate stage in the AI evolutionary lineage.

The Lineage represents the causal evolution of AI systems:
1. GOFAI (Good Old-Fashioned AI) - Symbolic reasoning
2. Classical Machine Learning - Statistical methods
3. Deep Learning - Neural networks & representation learning
4. Reinforcement Learning - Optimization & autonomous decision-making
5. Autonomous Agents - Continuous perception-action loops
6. MCP-style Multi-Agent Orchestration - Distributed intelligence systems
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Dict, Optional


class LineageStage(Enum):
    """Evolutionary stages of AI systems."""
    GOFAI = "gofai"
    CLASSICAL_ML = "classical_ml"
    DEEP_LEARNING = "deep_learning"
    REINFORCEMENT_LEARNING = "reinforcement_learning"
    AUTONOMOUS_AGENTS = "autonomous_agents"
    MCP_ORCHESTRATION = "mcp_orchestration"


@dataclass
class LineageMapping:
    """Result of mapping a problem to the lineage."""
    primary_stage: LineageStage
    secondary_stages: List[LineageStage]
    justification: str
    previous_stage_limitations: Dict[str, str]
    emerging_capabilities: List[str]


class LineageMapper:
    """
    Maps a problem classification to the appropriate lineage stage(s).
    
    This mapper uses problem characteristics to determine which AI paradigm
    is most suitable and justifies the selection through causal reasoning.
    """
    
    # Stage characteristics and requirements
    STAGE_CHARACTERISTICS = {
        LineageStage.GOFAI: {
            "description": "Symbolic reasoning with explicit rules",
            "use_cases": ["rule-based systems", "expert systems", "logical inference"],
            "requires": ["explicit knowledge representation", "domain expertise"],
            "strengths": ["interpretability", "determinism", "efficiency for simple domains"],
            "limitations": ["knowledge brittleness", "scaling issues", "difficulty with uncertainty"],
        },
        LineageStage.CLASSICAL_ML: {
            "description": "Statistical learning from structured data",
            "use_cases": ["classification", "regression", "clustering"],
            "requires": ["labeled data", "feature engineering", "structured data"],
            "strengths": ["data-driven", "handles uncertainty", "well-understood"],
            "limitations": ["manual feature engineering", "limited to structured data", "struggles with complex patterns"],
        },
        LineageStage.DEEP_LEARNING: {
            "description": "Neural networks learning representations",
            "use_cases": ["computer vision", "NLP", "audio processing", "complex pattern recognition"],
            "requires": ["large datasets", "computational resources", "domain data"],
            "strengths": ["automatic representation learning", "handles unstructured data", "end-to-end learning"],
            "limitations": ["data hunger", "computational cost", "black-box interpretation"],
        },
        LineageStage.REINFORCEMENT_LEARNING: {
            "description": "Learning through interaction and reward optimization",
            "use_cases": ["game playing", "robotics control", "resource optimization", "sequential decision-making"],
            "requires": ["reward function", "interaction environment", "exploration budget"],
            "strengths": ["learns optimal policies", "handles sequential decisions", "discovers novel strategies"],
            "limitations": ["sample inefficiency", "reward shaping difficulty", "stability issues"],
        },
        LineageStage.AUTONOMOUS_AGENTS: {
            "description": "Continuous perception-action loops with agency",
            "use_cases": ["autonomous systems", "research assistants", "dynamic environments"],
            "requires": ["perception capability", "action space", "goal representation"],
            "strengths": ["real-time adaptation", "autonomy", "multi-modal integration"],
            "limitations": ["complexity management", "safety guarantees", "partial observability"],
        },
        LineageStage.MCP_ORCHESTRATION: {
            "description": "Multi-agent systems with distributed intelligence and protocols",
            "use_cases": ["multi-agent coordination", "complex system orchestration", "scalable intelligence"],
            "requires": ["agent communication protocol", "distributed architecture", "coordination logic"],
            "strengths": ["scalability", "specialization", "fault tolerance", "modularity"],
            "limitations": ["coordination overhead", "emergent complexity", "debugging difficulty"],
        },
    }
    
    def __init__(self):
        """Initialize the LineageMapper."""
        self.stage_characteristics = self.STAGE_CHARACTERISTICS
    
    def map_problem(
        self,
        problem_type: str,
        domain: str,
        constraints: Dict[str, any],
        requirements: List[str],
    ) -> LineageMapping:
        """
        Map a problem to appropriate lineage stage(s).
        
        Args:
            problem_type: Type of problem (e.g., "classification", "agent_coordination")
            domain: Application domain (e.g., "medical", "finance")
            constraints: System constraints (data size, latency, interpretability needs, etc.)
            requirements: Functional requirements for the system
            
        Returns:
            LineageMapping with primary stage, secondary stages, and justification
        """
        
        # Score each stage based on problem characteristics
        stage_scores = self._score_stages(problem_type, domain, constraints, requirements)
        
        # Determine primary and secondary stages
        primary_stage = max(stage_scores, key=stage_scores.get)
        secondary_stages = [
            stage for stage, score in sorted(
                stage_scores.items(),
                key=lambda x: x[1],
                reverse=True
            )[1:3]
        ]
        
        # Generate justification
        justification = self._generate_justification(
            primary_stage,
            problem_type,
            constraints,
            stage_scores
        )
        
        # Identify limitations of previous stages
        previous_limitations = self._identify_previous_limitations(primary_stage)
        
        # Identify emerging capabilities
        emerging_caps = self._identify_capabilities(primary_stage)
        
        return LineageMapping(
            primary_stage=primary_stage,
            secondary_stages=secondary_stages,
            justification=justification,
            previous_stage_limitations=previous_limitations,
            emerging_capabilities=emerging_caps,
        )
    
    def _score_stages(
        self,
        problem_type: str,
        domain: str,
        constraints: Dict,
        requirements: List[str],
    ) -> Dict[LineageStage, float]:
        """Score each lineage stage for suitability."""
        scores = {}
        
        for stage in LineageStage:
            score = 0.0
            characteristics = self.stage_characteristics[stage]
            
            # Score based on use case match
            for use_case in characteristics["use_cases"]:
                if use_case.lower() in problem_type.lower():
                    score += 2.0
            
            # Score based on requirement match
            for req in requirements:
                if req.lower() in str(characteristics["requires"]).lower():
                    score += 1.5
            
            # Score based on strength relevance
            if constraints.get("interpretability_required") and \
               "interpretability" in str(characteristics["strengths"]).lower():
                score += 2.0
            
            if constraints.get("real_time_required") and \
               stage in [LineageStage.AUTONOMOUS_AGENTS, LineageStage.MCP_ORCHESTRATION]:
                score += 1.5
            
            if constraints.get("large_scale_data") and \
               stage in [LineageStage.DEEP_LEARNING, LineageStage.MCP_ORCHESTRATION]:
                score += 1.5
            
            scores[stage] = max(score, 0.1)  # Minimum score
        
        return scores
    
    def _generate_justification(
        self,
        primary_stage: LineageStage,
        problem_type: str,
        constraints: Dict,
        all_scores: Dict,
    ) -> str:
        """Generate human-readable justification for stage selection."""
        stage_info = self.stage_characteristics[primary_stage]
        
        justification = (
            f"Selected {primary_stage.value.upper()} for this {problem_type} problem.\n\n"
            f"This stage is suited because:\n"
            f"- {stage_info['description']}\n"
            f"- Primary strengths: {', '.join(stage_info['strengths'])}\n"
        )
        
        if constraints:
            justification += f"\nConstraints satisfied: {', '.join(constraints.keys())}\n"
        
        return justification
    
    def _identify_previous_limitations(self, current_stage: LineageStage) -> Dict[str, str]:
        """Identify what limitations led to selection of this stage."""
        limitations = {}
        
        # Map previous stage to current
        stage_sequence = [
            LineageStage.GOFAI,
            LineageStage.CLASSICAL_ML,
            LineageStage.DEEP_LEARNING,
            LineageStage.REINFORCEMENT_LEARNING,
            LineageStage.AUTONOMOUS_AGENTS,
            LineageStage.MCP_ORCHESTRATION,
        ]
        
        current_idx = stage_sequence.index(current_stage)
        if current_idx > 0:
            previous_stage = stage_sequence[current_idx - 1]
            limitations[previous_stage.value] = (
                f"{previous_stage.value} limitations: "
                f"{', '.join(self.stage_characteristics[previous_stage]['limitations'])}"
            )
        
        return limitations
    
    def _identify_capabilities(self, stage: LineageStage) -> List[str]:
        """Identify new capabilities enabled by this stage."""
        return self.stage_characteristics[stage]["strengths"]

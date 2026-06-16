"""
ConstraintAnalyzer: Analyzes system constraints and their implications.

Determines how constraints affect architecture design decisions.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class ConstraintAnalysis:
    """Analysis of system constraints and implications."""
    critical_constraints: List[str]
    architectural_implications: Dict[str, str]
    trade_offs: List[str]
    recommendations: List[str]


class ConstraintAnalyzer:
    """Analyzes system constraints and their architectural implications."""
    
    CONSTRAINT_IMPLICATIONS = {
        "interpretability_required": {
            "implications": [
                "Prefer simpler models over deep architectures",
                "Use feature importance analysis",
                "Implement explainability layers",
                "Avoid black-box ensemble methods",
            ],
            "trade_offs": ["Accuracy may be lower than black-box models"],
            "architectural_choice": "Classical ML or GOFAI with explainability",
        },
        "real_time_required": {
            "implications": [
                "Minimize inference time",
                "Use edge computing where possible",
                "Implement caching strategies",
                "Avoid heavy preprocessing",
            ],
            "trade_offs": ["May sacrifice accuracy for speed"],
            "architectural_choice": "Lightweight models or rule-based systems",
        },
        "large_scale_data": {
            "implications": [
                "Use distributed computing",
                "Implement data pipeline optimization",
                "Consider deep learning for representation learning",
                "Use batch processing and streaming",
            ],
            "trade_offs": ["Complexity increases", "Higher infrastructure cost"],
            "architectural_choice": "Deep Learning or MCP orchestration",
        },
        "privacy_critical": {
            "implications": [
                "Implement data anonymization",
                "Use federated learning where applicable",
                "Ensure compliance with regulations (GDPR, etc.)",
                "Minimize data storage",
            ],
            "trade_offs": ["Model performance may be affected"],
            "architectural_choice": "Federated or edge-based architectures",
        },
        "safety_critical": {
            "implications": [
                "Implement extensive validation",
                "Use formal verification where possible",
                "Implement fallback mechanisms",
                "Add monitoring and alerting",
            ],
            "trade_offs": ["Increased development overhead"],
            "architectural_choice": "Rule-based or hybrid architectures with safety guarantees",
        },
    }
    
    def analyze(self, constraints: Dict[str, bool]) -> ConstraintAnalysis:
        """
        Analyze constraints and determine implications.
        
        Args:
            constraints: Dictionary of constraint flags
            
        Returns:
            ConstraintAnalysis with architectural implications
        """
        active_constraints = [c for c, active in constraints.items() if active]
        
        implications = {}
        trade_offs = []
        recommendations = []
        
        for constraint in active_constraints:
            if constraint in self.CONSTRAINT_IMPLICATIONS:
                info = self.CONSTRAINT_IMPLICATIONS[constraint]
                
                for impl in info["implications"]:
                    implications[constraint] = impl
                
                trade_offs.extend(info["trade_offs"])
                recommendations.append(info["architectural_choice"])
        
        return ConstraintAnalysis(
            critical_constraints=active_constraints,
            architectural_implications=implications,
            trade_offs=list(set(trade_offs)),
            recommendations=list(set(recommendations)),
        )

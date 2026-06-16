"""
SystemClassifier: Classifies AI problems into structured categories.

Analyzes natural language descriptions to determine:
- Problem type and domain
- System constraints
- Functional requirements
- Data characteristics
"""

from dataclasses import dataclass
from typing import List, Dict, Optional
from enum import Enum


class ProblemType(Enum):
    """Enumeration of problem types in AI systems."""
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    CLUSTERING = "clustering"
    OPTIMIZATION = "optimization"
    SEQUENCE_PREDICTION = "sequence_prediction"
    ANOMALY_DETECTION = "anomaly_detection"
    DECISION_MAKING = "decision_making"
    COORDINATION = "coordination"
    UNKNOWN = "unknown"


@dataclass
class ProblemInterpretation:
    """Structured interpretation of a problem statement."""
    problem_type: ProblemType
    domain: str
    description: str
    constraints: Dict[str, any]
    requirements: List[str]
    data_characteristics: Dict[str, any]
    scope: str


class SystemClassifier:
    """
    Analyzes natural language problem descriptions and classifies them.
    
    This classifier converts unstructured user intent into structured
    problem specifications that can be processed by the system generator.
    """
    
    # Keyword mappings for classification
    PROBLEM_TYPE_KEYWORDS = {
        ProblemType.CLASSIFICATION: [
            "classify", "categorize", "label", "detect", "identify", "predict class",
            "binary classification", "multi-class", "sentiment", "spam detection"
        ],
        ProblemType.REGRESSION: [
            "predict value", "estimate", "forecast", "regression", "continuous",
            "time series", "price prediction", "demand forecasting"
        ],
        ProblemType.CLUSTERING: [
            "cluster", "group", "segment", "unsupervised", "community detection",
            "customer segmentation"
        ],
        ProblemType.OPTIMIZATION: [
            "optimize", "maximize", "minimize", "best solution", "resource allocation",
            "route planning", "scheduling", "allocation"
        ],
        ProblemType.SEQUENCE_PREDICTION: [
            "sequence", "time series", "next step", "temporal", "forecasting",
            "language model", "generation"
        ],
        ProblemType.ANOMALY_DETECTION: [
            "anomaly", "outlier", "fraud", "unusual pattern", "deviation",
            "anomaly detection"
        ],
        ProblemType.DECISION_MAKING: [
            "decide", "decision", "policy", "agent", "autonomous", "action",
            "control", "planning"
        ],
        ProblemType.COORDINATION: [
            "coordinate", "orchestrate", "multi-agent", "distributed", "cooperation",
            "collaboration", "fleet"
        ],
    }
    
    DOMAIN_KEYWORDS = {
        "finance": ["stock", "trading", "credit", "loan", "banking", "finance", "fraud", "transaction"],
        "healthcare": ["medical", "diagnosis", "patient", "disease", "clinical", "health", "treatment"],
        "e-commerce": ["product", "recommendation", "customer", "retail", "shopping", "purchase"],
        "nlp": ["text", "language", "nlp", "document", "sentiment", "translation", "dialogue"],
        "vision": ["image", "video", "visual", "computer vision", "detection", "segmentation"],
        "robotics": ["robot", "control", "motor", "manipulation", "autonomous", "movement"],
        "security": ["security", "attack", "intrusion", "threat", "vulnerability", "malware"],
        "transportation": ["vehicle", "traffic", "route", "navigation", "autonomous driving", "fleet"],
        "supply_chain": ["supply", "logistics", "inventory", "warehouse", "distribution"],
    }
    
    CONSTRAINT_KEYWORDS = {
        "interpretability_required": ["interpretable", "explainable", "transparent", "understand", "why"],
        "real_time_required": ["real-time", "low latency", "immediate", "responsive", "quick"],
        "large_scale_data": ["big data", "large dataset", "millions", "scale", "distributed"],
        "privacy_critical": ["privacy", "private", "gdpr", "sensitive", "confidential"],
        "safety_critical": ["safety", "critical", "safe", "reliability", "guarantee"],
    }
    
    def __init__(self):
        """Initialize the SystemClassifier."""
        self.problem_keywords = self.PROBLEM_TYPE_KEYWORDS
        self.domain_keywords = self.DOMAIN_KEYWORDS
        self.constraint_keywords = self.CONSTRAINT_KEYWORDS
    
    def classify(self, user_intent: str) -> ProblemInterpretation:
        """
        Classify a natural language problem statement.
        
        Args:
            user_intent: Natural language description of the system to build
            
        Returns:
            ProblemInterpretation with structured classification
        """
        intent_lower = user_intent.lower()
        
        # Determine problem type
        problem_type = self._determine_problem_type(intent_lower)
        
        # Determine domain
        domain = self._determine_domain(intent_lower)
        
        # Extract constraints
        constraints = self._extract_constraints(intent_lower)
        
        # Extract requirements
        requirements = self._extract_requirements(user_intent)
        
        # Analyze data characteristics
        data_characteristics = self._analyze_data_characteristics(intent_lower)
        
        # Determine scope
        scope = self._determine_scope(intent_lower)
        
        return ProblemInterpretation(
            problem_type=problem_type,
            domain=domain,
            description=user_intent,
            constraints=constraints,
            requirements=requirements,
            data_characteristics=data_characteristics,
            scope=scope,
        )
    
    def _determine_problem_type(self, intent_lower: str) -> ProblemType:
        """Determine the primary problem type from keywords."""
        scores = {}
        
        for problem_type, keywords in self.problem_keywords.items():
            score = sum(1 for keyword in keywords if keyword in intent_lower)
            scores[problem_type] = score
        
        if max(scores.values()) == 0:
            return ProblemType.UNKNOWN
        
        return max(scores, key=scores.get)
    
    def _determine_domain(self, intent_lower: str) -> str:
        """Determine the application domain."""
        domain_scores = {}
        
        for domain, keywords in self.domain_keywords.items():
            score = sum(1 for keyword in keywords if keyword in intent_lower)
            domain_scores[domain] = score
        
        if max(domain_scores.values()) == 0:
            return "general"
        
        return max(domain_scores, key=domain_scores.get)
    
    def _extract_constraints(self, intent_lower: str) -> Dict[str, bool]:
        """Extract system constraints from the description."""
        constraints = {}
        
        for constraint, keywords in self.constraint_keywords.items():
            constraints[constraint] = any(keyword in intent_lower for keyword in keywords)
        
        return {k: v for k, v in constraints.items() if v}
    
    def _extract_requirements(self, user_intent: str) -> List[str]:
        """Extract functional requirements."""
        requirements = []
        
        # Parse for common requirement patterns
        requirement_patterns = {
            "accuracy": ["high accuracy", "accurate", "precision"],
            "scalability": ["scale", "scalable", "millions", "billions"],
            "latency": ["fast", "latency", "responsive", "real-time"],
            "reliability": ["reliable", "robust", "fault-tolerant"],
            "modularity": ["modular", "extensible", "pluggable"],
        }
        
        intent_lower = user_intent.lower()
        for req, patterns in requirement_patterns.items():
            if any(pattern in intent_lower for pattern in patterns):
                requirements.append(req)
        
        return requirements
    
    def _analyze_data_characteristics(self, intent_lower: str) -> Dict[str, any]:
        """Analyze data characteristics mentioned in the description."""
        characteristics = {
            "structured": "structured" in intent_lower or "tabular" in intent_lower,
            "unstructured": any(term in intent_lower for term in ["text", "image", "audio", "video"]),
            "time_series": "time series" in intent_lower or "temporal" in intent_lower,
            "high_dimensional": "high dimensional" in intent_lower or "features" in intent_lower,
            "streaming": "stream" in intent_lower or "real-time" in intent_lower,
            "labeled": "labeled" in intent_lower or "supervised" in intent_lower,
            "unlabeled": "unlabeled" in intent_lower or "unsupervised" in intent_lower,
        }
        
        return {k: v for k, v in characteristics.items() if v}
    
    def _determine_scope(self, intent_lower: str) -> str:
        """Determine the scope (prototype, MVP, production)."""
        if any(term in intent_lower for term in ["prototype", "proof of concept", "poc", "experimental"]):
            return "prototype"
        elif any(term in intent_lower for term in ["mvp", "minimum viable", "beta"]):
            return "mvp"
        else:
            return "production"

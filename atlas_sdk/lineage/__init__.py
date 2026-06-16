"""
Lineage module: Domain knowledge about AI system evolution.
"""

__all__ = ["LINEAGE_KNOWLEDGE"]

LINEAGE_KNOWLEDGE = {
    "stages": {
        "gofai": {
            "name": "Good Old-Fashioned AI (GOFAI)",
            "era": "1950s-1980s",
            "description": "Symbolic reasoning with explicit knowledge representation",
            "key_concepts": ["knowledge representation", "symbolic reasoning", "inference engines"],
            "limitations_addressed": "Pre-AI had no way to encode knowledge",
            "problems_solved": ["expert systems", "rule-based systems", "logical inference"],
        },
        "classical_ml": {
            "name": "Classical Machine Learning",
            "era": "1980s-2010s",
            "description": "Statistical learning from structured data",
            "key_concepts": ["probabilistic models", "feature engineering", "parametric learning"],
            "limitations_addressed": "GOFAI couldn't handle uncertainty and scale",
            "problems_solved": ["classification", "regression", "clustering", "anomaly detection"],
        },
        "deep_learning": {
            "name": "Deep Learning",
            "era": "2010s-present",
            "description": "Neural networks learning representations automatically",
            "key_concepts": ["neural networks", "backpropagation", "representation learning"],
            "limitations_addressed": "Manual feature engineering doesn't scale",
            "problems_solved": ["computer vision", "NLP", "audio processing", "end-to-end learning"],
        },
        "reinforcement_learning": {
            "name": "Reinforcement Learning",
            "era": "2000s-present",
            "description": "Learning through interaction and reward optimization",
            "key_concepts": ["policy optimization", "reward shaping", "exploration-exploitation"],
            "limitations_addressed": "Supervised learning assumes fixed dataset",
            "problems_solved": ["game playing", "robotics", "control", "sequential decision-making"],
        },
        "autonomous_agents": {
            "name": "Autonomous Agent Systems",
            "era": "2020s-present",
            "description": "Continuous perception-action loops with agency",
            "key_concepts": ["perception-action loops", "agency", "goal-directed behavior"],
            "limitations_addressed": "Offline learning doesn't handle dynamic environments",
            "problems_solved": ["autonomous systems", "dynamic environments", "research assistants"],
        },
        "mcp_orchestration": {
            "name": "MCP-style Multi-Agent Orchestration",
            "era": "2024-present",
            "description": "Distributed intelligence through standardized protocols",
            "key_concepts": ["agent communication", "protocol-based integration", "specialization"],
            "limitations_addressed": "Single agents can't handle complex system-level problems",
            "problems_solved": ["system orchestration", "scalable intelligence", "multi-agent coordination"],
        },
    },
    "causal_chain": [
        {
            "from": "symbolic_reasoning",
            "to": "classical_ml",
            "because": "GOFAI was brittle and couldn't handle uncertainty",
        },
        {
            "from": "classical_ml",
            "to": "deep_learning",
            "because": "Manual feature engineering doesn't scale to complex domains",
        },
        {
            "from": "deep_learning",
            "to": "reinforcement_learning",
            "because": "Supervised learning can't handle sequential, interactive decision-making",
        },
        {
            "from": "reinforcement_learning",
            "to": "autonomous_agents",
            "because": "Offline agents need continuous perception and adaptation loops",
        },
        {
            "from": "autonomous_agents",
            "to": "mcp_orchestration",
            "because": "Single agents can't orchestrate complex, multi-component systems at scale",
        },
    ],
}

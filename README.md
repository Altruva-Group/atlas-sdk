<div align="center">
  <img src="assets/ATLAS_AI.png" width="60%" alt="ATLAS-SDK" />
</div>

# ATLAS-SDK: System Generator

**ATLAS-SDK** is a Python package that generates AI system architectures grounded in causal reasoning. It's part of the **ATLAS Ecosystem** under **Altruva Group**.

---

## 🎯 What is ATLAS-SDK?

ATLAS-SDK answers the question: **"How do I build an intelligent system?"**

Given a problem description, ATLAS-SDK generates:

- **Multi-stage architectures** — Decomposed into logical reasoning stages
- **Problem analysis** — Constraint identification and system classification
- **Code scaffolds** — Ready-to-implement templates
- **Evolution paths** — Roadmap for system improvement

**Type**: Python/PyPI Package + CLI  
**Primary Audience**: Developers, Engineers, Architects  
**Status**: ✅ v0.1.0 Released  
**Organization**: [Altruva Group](https://github.com/altruva-group)

---

## 📚 Connected Projects

- **ATLAS-AI**: The reasoning engine trained on causal AI evolution. Understand the foundations that power ATLAS-SDK.
  - Repo: [altruva-lab/2_ATLAS_AI](../../2_ALTRUVA_LABS/2_ATLAS_AI/)
  - Read: [ATLAS-AI documentation](../../2_ALTRUVA_LABS/2_ATLAS_AI/README.md)

- **LINEAGE**: The causal curriculum underlying ATLAS-AI.
  - Repo: [altruva-lab/1_LINEAGE](../../2_ALTRUVA_LABS/1_LINEAGE/)
  - Read: [LINEAGE_GUIDE.md](./docs/LINEAGE_GUIDE.md)

---

## 🚀 Quick Start

### Installation

```bash
pip install atlas-sdk
```

### Command-Line Usage

```bash
# Generate an AI system architecture
atlas-sdk generate "fraud detection for credit card transactions"

# Outputs:
# - problem_analysis.md
# - architecture.yaml
# - src/ (code scaffold)
# - EVOLUTION.md (improvement roadmap)
```

### Python API

```python
from atlas_sdk.generator import SystemGenerator

generator = SystemGenerator()

system = generator.generate(
    problem="fraud detection for credit card transactions",
    constraints=["real-time", "low_false_positive_rate"],
)

print(system.architecture)
print(system.code_scaffold)
```

---

## 📖 Documentation

- [ATLAS-SDK Guide](./docs/ATLAS_SDK_GUIDE.md) — Feature overview and workflows
- [API Reference](./docs/API_REFERENCE.md) — Complete API documentation
- [Architecture Guide](./docs/ARCHITECTURE.md) — Design principles and patterns
- [Getting Started](./docs/GETTING_STARTED.md) — Setup and first steps
- [Installation Guide](./docs/INSTALLATION.md) — Detailed environment setup

---

## 📂 Project Structure

```
atlas_sdk/
├── core/               # Constraint analysis, classification
├── architecture/       # Multi-stage system design
├── generator/          # Output generation
├── lineage/            # Integration with LINEAGE
├── scaffold/           # Code generation
├── templates/          # Templates for different system types
├── utils/              # Utility functions
└── cli.py              # Command-line interface
docs/                   # Documentation
examples/               # Example usage
tests/                  # Test suite
```

---

## 🔗 ATLAS-AI & LINEAGE Integration

ATLAS-SDK is powered by:

1. **ATLAS-AI**: A fine-tuned model that understands causal AI evolution
2. **LINEAGE**: The foundational curriculum on which ATLAS-AI is trained

This ensures every generated system is grounded in proven design principles, not just pattern matching.

---

## 🌍 The ATLAS Ecosystem

ATLAS consists of two complementary, independently-maintained projects:

| | **ATLAS-AI** | **ATLAS-SDK** |
|---|---|---|
| **Purpose** | Learn the "why" | Build the "how" |
| **Type** | Fine-tuned Model | System Generator |
| **Users** | Students, Educators | Engineers, Architects |
| **Org** | Altruva Lab | Altruva Group |

**Vision**: AI systems should be built on causal understanding, not mere pattern recognition.

---

## 📝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

---

## 📄 License

This project is licensed under the [Apache License 2.0](./LICENSE).

---

## 👥 Maintainers

ATLAS-SDK is maintained by the **Altruva Group** product engineering team. For questions or collaboration:

- 📧 Email: [altruvagroup@gmail.com](mailto:altruvagroup@gmail.com)
- 🤝 GitHub: [altruva-group](https://github.com/altruva-group)

---

**Part of the ATLAS Ecosystem** — *Grounding AI in Causal Understanding*

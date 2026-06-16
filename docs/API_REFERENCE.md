# Atlas SDK - API Reference

## Core Components

### SystemGenerator

Main entry point for generating AI system designs.

```python
from atlas_sdk.generator.system_generator import SystemGenerator

# Initialize
generator = SystemGenerator()

# Generate design from intent
design = generator.generate(user_intent: str) -> SystemDesign
```

**Returns**: `SystemDesign` object containing:
- `problem_interpretation`: Structured problem analysis
- `lineage_mapping`: Selected AI stages and justification
- `multi_stage_architecture`: Complete architecture design
- `scaffold_structure`: Project folder structure
- `bootstrap_code`: Initial code templates
- `evolution_path`: Upgrade paths between stages
- `design_assumptions`: Explicit system assumptions
- `formatted_output`: Human-readable design document

### SystemClassifier

Analyzes natural language problem statements.

```python
from atlas_sdk.core.system_classifier import SystemClassifier

classifier = SystemClassifier()
interpretation = classifier.classify(user_intent: str) -> ProblemInterpretation
```

**Returns**: `ProblemInterpretation` with:
- `problem_type`: Detected problem type (classification, regression, etc.)
- `domain`: Application domain
- `constraints`: System constraints (interpretability, real-time, etc.)
- `requirements`: Functional requirements
- `data_characteristics`: Properties of the data
- `scope`: Prototype, MVP, or production

### LineageMapper

Maps problems to appropriate AI evolution stages.

```python
from atlas_sdk.core.lineage_mapper import LineageMapper

mapper = LineageMapper()
mapping = mapper.map_problem(
    problem_type: str,
    domain: str,
    constraints: Dict,
    requirements: List[str]
) -> LineageMapping
```

**Returns**: `LineageMapping` with:
- `primary_stage`: Selected LineageStage
- `secondary_stages`: Alternative stages
- `justification`: Reasoning for selection
- `previous_stage_limitations`: Why earlier stages insufficient
- `emerging_capabilities`: New capabilities at this stage

### MultiStageArchitectureDesigner

Designs multi-stage system architectures.

```python
from atlas_sdk.architecture.multi_stage_designer import MultiStageArchitectureDesigner

designer = MultiStageArchitectureDesigner()
architecture = designer.design_architecture(
    problem_description: str,
    primary_stage: LineageStage,
    secondary_stages: List[LineageStage],
    constraints: Dict,
    requirements: List[str]
) -> MultiStageArchitecture
```

**Returns**: `MultiStageArchitecture` with:
- `stage_1`: Baseline system design
- `stage_2`: Enhanced system design
- `stage_3`: Advanced system design
- `upgrade_paths`: How to migrate between stages
- `system_assumptions`: Design assumptions
- `deployment_model`: Recommended deployment

### ConstraintAnalyzer

Analyzes system constraints and implications.

```python
from atlas_sdk.core.constraint_analyzer import ConstraintAnalyzer

analyzer = ConstraintAnalyzer()
analysis = analyzer.analyze(constraints: Dict) -> ConstraintAnalysis
```

**Returns**: `ConstraintAnalysis` with:
- `critical_constraints`: Active constraints
- `architectural_implications`: How constraints affect design
- `trade_offs`: Design trade-offs
- `recommendations`: Architectural recommendations

## Data Models

### LineageStage

Enum of AI evolution stages:
- `GOFAI`: Symbolic AI
- `CLASSICAL_ML`: Statistical learning
- `DEEP_LEARNING`: Neural networks
- `REINFORCEMENT_LEARNING`: Interactive optimization
- `AUTONOMOUS_AGENTS`: Perception-action loops
- `MCP_ORCHESTRATION`: Multi-agent systems

### ProblemType

Enum of problem classifications:
- `CLASSIFICATION`: Binary/multi-class classification
- `REGRESSION`: Continuous value prediction
- `CLUSTERING`: Unsupervised grouping
- `OPTIMIZATION`: Resource optimization
- `SEQUENCE_PREDICTION`: Sequential/time series
- `ANOMALY_DETECTION`: Outlier detection
- `DECISION_MAKING`: Policy learning
- `COORDINATION`: Multi-agent coordination

## Exceptions

### ValidationError

Raised when input validation fails.

```python
from atlas_sdk.utils.validators import ValidationError

try:
    validate_input(user_intent)
except ValidationError as e:
    print(f"Invalid input: {e}")
```

## Examples

### Generate Fraud Detection System

```python
from atlas_sdk.generator.system_generator import SystemGenerator

generator = SystemGenerator()
design = generator.generate(
    "Build fraud detection for credit card transactions "
    "with real-time processing and explainability"
)

# Access components
print(design.problem_interpretation)
print(design.lineage_mapping)
print(design.formatted_output)
```

### Analyze Constraints

```python
from atlas_sdk.core.constraint_analyzer import ConstraintAnalyzer

constraints = {
    "interpretability_required": True,
    "real_time_required": True,
    "large_scale_data": False,
}

analyzer = ConstraintAnalyzer()
analysis = analyzer.analyze(constraints)

for implication in analysis.architectural_implications.values():
    print(implication)
```

### Map to Lineage Stage

```python
from atlas_sdk.core.lineage_mapper import LineageMapper

mapper = LineageMapper()
mapping = mapper.map_problem(
    problem_type="classification",
    domain="finance",
    constraints={"real_time_required": True},
    requirements=["accuracy", "interpretability"],
)

print(f"Selected stage: {mapping.primary_stage.value}")
print(f"Justification: {mapping.justification}")
```

## CLI Interface

### generate command

```bash
atlas-sdk generate "problem description" [options]

Options:
  -o, --output FILE    Save design to JSON file
  --pretty             Pretty-print output
```

### info command

```bash
atlas-sdk info [topic]

Topics:
  lineage    Show AI evolutionary lineage
  stages     Show detailed stage information
```

## Configuration

Create `config/config.yaml`:

```yaml
atlas:
  version: "0.1.0"
  
generation:
  max_stages: 3
  include_bootstrap: true
  include_scaffold: true

output:
  format: "structured"  # or "json", "markdown"
  pretty_print: true

system:
  log_level: "INFO"
  cache_enabled: true
```

## Best Practices

1. **Start Simple**: Begin with Stage 1, upgrade as needed
2. **Understand Trade-offs**: Each stage has inherent trade-offs
3. **Respect Constraints**: Let constraints guide your choice
4. **Plan Upgrades**: Consider evolution path from the start
5. **Document Assumptions**: Explicitly state design assumptions

## See Also

- [Developer Guide](DEVELOPER_GUIDE.md)
- [Lineage Guide](LINEAGE_GUIDE.md)
- [Examples](../examples/)

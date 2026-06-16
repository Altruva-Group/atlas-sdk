"""
SystemGenerator: Main orchestration of Atlas SDK.

The entry point that takes user intent and generates complete AI system designs.
"""

from dataclasses import dataclass
from typing import Optional
from atlas_sdk.core.lineage_mapper import LineageMapper
from atlas_sdk.core.system_classifier import SystemClassifier
from atlas_sdk.core.constraint_analyzer import ConstraintAnalyzer
from atlas_sdk.architecture.multi_stage_designer import MultiStageArchitectureDesigner
from atlas_sdk.generator.output_formatter import OutputFormatter


@dataclass
class SystemDesign:
    """Complete system design output from Atlas SDK."""
    problem_interpretation: dict
    lineage_mapping: dict
    multi_stage_architecture: dict
    scaffold_structure: dict
    bootstrap_code: dict
    evolution_path: dict
    design_assumptions: list
    formatted_output: str


class SystemGenerator:
    """
    Main Atlas SDK system generator.
    
    Orchestrates the complete workflow:
    1. Classify the problem
    2. Map to appropriate lineage stage(s)
    3. Design multi-stage architecture
    4. Generate project scaffold
    5. Create bootstrap code
    6. Define evolution paths
    """
    
    def __init__(self):
        """Initialize all components."""
        self.classifier = SystemClassifier()
        self.lineage_mapper = LineageMapper()
        self.constraint_analyzer = ConstraintAnalyzer()
        self.architecture_designer = MultiStageArchitectureDesigner()
        self.formatter = OutputFormatter()
    
    def generate(self, user_intent: str) -> SystemDesign:
        """
        Generate complete AI system design from user intent.
        
        Args:
            user_intent: Natural language description of system to build
            
        Returns:
            Complete SystemDesign with architecture, scaffold, and code
        """
        
        # Step 1: Classify problem
        problem_interpretation = self.classifier.classify(user_intent)
        
        # Step 2: Map to lineage stage(s)
        lineage_mapping = self.lineage_mapper.map_problem(
            problem_type=problem_interpretation.problem_type.value,
            domain=problem_interpretation.domain,
            constraints=problem_interpretation.constraints,
            requirements=problem_interpretation.requirements,
        )
        
        # Step 3: Analyze constraints
        constraint_analysis = self.constraint_analyzer.analyze(
            problem_interpretation.constraints
        )
        
        # Step 4: Design multi-stage architecture
        multi_stage_arch = self.architecture_designer.design_architecture(
            problem_description=user_intent,
            primary_stage=lineage_mapping.primary_stage,
            secondary_stages=lineage_mapping.secondary_stages,
            constraints=problem_interpretation.constraints,
            requirements=problem_interpretation.requirements,
        )
        
        # Step 5: Generate scaffold structure
        scaffold_structure = self._generate_scaffold_structure(
            problem_interpretation.domain,
            lineage_mapping.primary_stage,
            multi_stage_arch,
        )
        
        # Step 6: Generate bootstrap code
        bootstrap_code = self._generate_bootstrap_code(
            lineage_mapping.primary_stage,
            scaffold_structure,
        )
        
        # Step 7: Define evolution path
        evolution_path = self._define_evolution_path(multi_stage_arch)
        
        # Step 8: Format complete output
        formatted_output = self.formatter.format_complete_output(
            problem_interpretation=problem_interpretation,
            lineage_mapping=lineage_mapping,
            constraint_analysis=constraint_analysis,
            multi_stage_arch=multi_stage_arch,
            scaffold_structure=scaffold_structure,
            bootstrap_code=bootstrap_code,
            evolution_path=evolution_path,
        )
        
        return SystemDesign(
            problem_interpretation=vars(problem_interpretation),
            lineage_mapping=vars(lineage_mapping),
            multi_stage_architecture=vars(multi_stage_arch),
            scaffold_structure=scaffold_structure,
            bootstrap_code=bootstrap_code,
            evolution_path=evolution_path,
            design_assumptions=multi_stage_arch.system_assumptions,
            formatted_output=formatted_output,
        )
    
    def _generate_scaffold_structure(
        self,
        domain: str,
        primary_stage,
        multi_stage_arch,
    ) -> dict:
        """Generate project folder and file structure."""
        
        project_name = f"{domain}-ai-system"
        
        structure = {
            "project_name": project_name,
            "root_folders": [
                "src",
                "data",
                "models",
                "tests",
                "docs",
                "config",
            ],
            "src_structure": {
                "core": "Core system logic",
                "models": "ML/DL model definitions",
                "agents": "Agent implementations",
                "api": "REST/gRPC API endpoints",
                "utils": "Utility functions",
                "orchestration": "Multi-agent coordination (if applicable)",
            },
            "key_files": [
                "main.py",
                "requirements.txt",
                "setup.py",
                "README.md",
                ".gitignore",
                "Dockerfile",
                "docker-compose.yml",
                "config/config.yaml",
            ]
        }
        
        return structure
    
    def _generate_bootstrap_code(self, primary_stage, scaffold_structure) -> dict:
        """Generate minimal working code bootstrap."""
        
        bootstrap = {
            "main_entry": self._generate_main_entry(primary_stage),
            "data_pipeline": self._generate_data_pipeline(primary_stage),
            "model_module": self._generate_model_module(primary_stage),
            "api_server": self._generate_api_server(),
            "requirements_txt": self._generate_requirements(primary_stage),
        }
        
        return bootstrap
    
    def _generate_main_entry(self, primary_stage) -> str:
        """Generate main.py entry point."""
        return f"""
#!/usr/bin/env python3
\"\"\"
Main entry point for {primary_stage.value} AI system.
\"\"\"

import logging
from src.core.system import AISystem
from src.utils.config import load_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    \"\"\"Initialize and run the AI system.\"\"\"
    logger.info("Initializing AI System ({primary_stage.value})...")
    
    # Load configuration
    config = load_config("config/config.yaml")
    
    # Initialize system
    system = AISystem(config)
    
    # Run system
    logger.info("System initialized successfully.")
    system.run()


if __name__ == "__main__":
    main()
""".strip()
    
    def _generate_data_pipeline(self, primary_stage) -> str:
        """Generate data pipeline module."""
        return """
class DataPipeline:
    \"\"\"Handles data loading, validation, and preprocessing.\"\"\"
    
    def __init__(self, config):
        self.config = config
        self.data_cache = {{}}
    
    def load_data(self, source_path):
        \"\"\"Load data from specified source.\"\"\"
        pass
    
    def validate_data(self, data):
        \"\"\"Validate data quality and format.\"\"\"
        pass
    
    def preprocess(self, data):
        \"\"\"Apply preprocessing transformations.\"\"\"
        pass
    
    def get_batches(self, data, batch_size):
        \"\"\"Generate batches for training.\"\"\"
        pass
""".strip()
    
    def _generate_model_module(self, primary_stage) -> str:
        """Generate model module."""
        return """
class Model:
    \"\"\"Base model class for AI system.\"\"\"
    
    def __init__(self, config):
        self.config = config
        self.is_trained = False
    
    def train(self, data):
        \"\"\"Train the model.\"\"\"
        pass
    
    def predict(self, input_data):
        \"\"\"Make predictions.\"\"\"
        pass
    
    def save(self, path):
        \"\"\"Save model to disk.\"\"\"
        pass
    
    def load(self, path):
        \"\"\"Load model from disk.\"\"\"
        pass
""".strip()
    
    def _generate_api_server(self) -> str:
        """Generate REST API server."""
        return """
from flask import Flask, request, jsonify
from src.core.system import AISystem


app = Flask(__name__)
system = AISystem()


@app.route("/predict", methods=["POST"])
def predict():
    \"\"\"API endpoint for predictions.\"\"\"
    data = request.json
    result = system.predict(data)
    return jsonify(result)


@app.route("/health", methods=["GET"])
def health():
    \"\"\"Health check endpoint.\"\"\"
    return jsonify({{"status": "healthy"}})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
""".strip()
    
    def _generate_requirements(self, primary_stage) -> str:
        """Generate requirements.txt."""
        base_requirements = [
            "numpy>=1.20.0",
            "pandas>=1.3.0",
            "scikit-learn>=0.24.0",
            "pyyaml>=5.4.0",
        ]
        
        if primary_stage.value in ["deep_learning", "reinforcement_learning", "autonomous_agents"]:
            base_requirements.extend([
                "torch>=1.9.0",
                "tensorflow>=2.6.0",
            ])
        
        if primary_stage.value in ["autonomous_agents", "mcp_orchestration"]:
            base_requirements.extend([
                "pydantic>=1.8.0",
                "aiohttp>=3.7.0",
            ])
        
        return "\n".join(base_requirements)
    
    def _define_evolution_path(self, multi_stage_arch) -> dict:
        """Define upgrade paths between stages."""
        paths = {
            "stage_1_description": multi_stage_arch.stage_1.purpose if multi_stage_arch.stage_1 else None,
            "stage_1_key_modules": multi_stage_arch.stage_1.key_modules if multi_stage_arch.stage_1 else None,
        }
        
        if multi_stage_arch.stage_2:
            paths["stage_1_to_2"] = {
                "description": multi_stage_arch.upgrade_paths.get("stage_1_to_2", ""),
                "stage_2_purpose": multi_stage_arch.stage_2.purpose,
                "modules_to_extend": multi_stage_arch.stage_2.key_modules,
                "new_capabilities": multi_stage_arch.stage_2.improvements_from_previous,
            }
        
        if multi_stage_arch.stage_3:
            paths["stage_2_to_3"] = {
                "description": multi_stage_arch.upgrade_paths.get("stage_2_to_3", ""),
                "stage_3_purpose": multi_stage_arch.stage_3.purpose,
                "modules_to_extend": multi_stage_arch.stage_3.key_modules,
                "new_capabilities": multi_stage_arch.stage_3.improvements_from_previous,
            }
        
        return paths

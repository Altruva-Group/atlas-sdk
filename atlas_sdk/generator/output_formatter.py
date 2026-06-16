"""
OutputFormatter: Formats system design output in structured format.
"""

from typing import Dict, Optional


class OutputFormatter:
    """Formats system design output according to Atlas SDK specification."""
    
    def format_complete_output(
        self,
        problem_interpretation,
        lineage_mapping,
        constraint_analysis,
        multi_stage_arch,
        scaffold_structure,
        bootstrap_code,
        evolution_path,
    ) -> str:
        """Format complete system design output."""
        
        output = []
        
        # Section 1: Problem Interpretation
        output.append(self._format_problem_interpretation(
            problem_interpretation,
            constraint_analysis
        ))
        
        # Section 2: Lineage Mapping
        output.append(self._format_lineage_mapping(lineage_mapping))
        
        # Section 3: Multi-Stage Evolution
        output.append(self._format_multi_stage_evolution(multi_stage_arch))
        
        # Section 4: Final System Architecture
        output.append(self._format_final_architecture(multi_stage_arch))
        
        # Section 5: Project Scaffold
        output.append(self._format_project_scaffold(scaffold_structure))
        
        # Section 6: Bootstrap Implementation
        output.append(self._format_bootstrap(bootstrap_code))
        
        # Section 7: Evolution Path
        output.append(self._format_evolution_path(evolution_path))
        
        # Section 8: Design Assumptions
        output.append(self._format_design_assumptions(multi_stage_arch))
        
        return "\n\n".join(output)
    
    def _format_problem_interpretation(self, interpretation, constraint_analysis) -> str:
        """Format problem interpretation section."""
        section = "=" * 80 + "\n"
        section += "1. PROBLEM INTERPRETATION\n"
        section += "=" * 80 + "\n\n"
        
        section += f"Problem Type: {interpretation.problem_type.value}\n"
        section += f"Domain: {interpretation.domain}\n"
        section += f"Scope: {interpretation.scope}\n"
        section += f"Description: {interpretation.description[:100]}...\n\n"
        
        section += "Constraints Identified:\n"
        for constraint in constraint_analysis.critical_constraints:
            section += f"  • {constraint}\n"
        
        section += "\nRequirements:\n"
        for req in interpretation.requirements:
            section += f"  • {req}\n"
        
        return section
    
    def _format_lineage_mapping(self, lineage_mapping) -> str:
        """Format lineage mapping section."""
        section = "=" * 80 + "\n"
        section += "2. LINEAGE MAPPING\n"
        section += "=" * 80 + "\n\n"
        
        section += f"Primary Stage: {lineage_mapping.primary_stage.value.upper()}\n"
        section += f"Secondary Stages: {', '.join([s.value for s in lineage_mapping.secondary_stages])}\n\n"
        
        section += "Justification:\n"
        section += lineage_mapping.justification + "\n\n"
        
        section += "Previous Stage Limitations:\n"
        for prev_stage, limitations in lineage_mapping.previous_stage_limitations.items():
            section += f"  • {limitations}\n"
        
        section += "\nEmerging Capabilities:\n"
        for cap in lineage_mapping.emerging_capabilities:
            section += f"  • {cap}\n"
        
        return section
    
    def _format_multi_stage_evolution(self, multi_stage_arch) -> str:
        """Format multi-stage system evolution."""
        section = "=" * 80 + "\n"
        section += "3. MULTI-STAGE SYSTEM EVOLUTION\n"
        section += "=" * 80 + "\n\n"
        
        # Stage 1
        if multi_stage_arch.stage_1:
            section += self._format_stage(multi_stage_arch.stage_1, 1)
        
        # Stage 2
        if multi_stage_arch.stage_2:
            section += self._format_stage(multi_stage_arch.stage_2, 2)
        
        # Stage 3
        if multi_stage_arch.stage_3:
            section += self._format_stage(multi_stage_arch.stage_3, 3)
        
        return section
    
    def _format_stage(self, stage_arch, stage_num: int) -> str:
        """Format a single stage architecture."""
        section = f"\n### STAGE {stage_num}: {stage_arch.stage.value.upper()}\n"
        section += f"Purpose: {stage_arch.purpose}\n\n"
        
        section += "Components:\n"
        for comp in stage_arch.components:
            section += f"  • {comp['name']}: {comp['responsibility']}\n"
        
        section += f"\nData Flow: {stage_arch.data_flow}\n\n"
        
        section += "Limitations of This Stage:\n"
        for limit in stage_arch.limitations:
            section += f"  • {limit}\n"
        
        section += "\nImprovements from Previous Stage:\n"
        for improvement in stage_arch.improvements_from_previous:
            section += f"  • {improvement}\n"
        
        return section
    
    def _format_final_architecture(self, multi_stage_arch) -> str:
        """Format final system architecture."""
        section = "=" * 80 + "\n"
        section += "4. FINAL SYSTEM ARCHITECTURE\n"
        section += "=" * 80 + "\n\n"
        
        # Use the most advanced stage available
        final_stage = multi_stage_arch.stage_3 or multi_stage_arch.stage_2 or multi_stage_arch.stage_1
        
        section += f"Architecture Type: {final_stage.stage.value.upper()}\n"
        section += f"Entry Point: {final_stage.entry_point}\n\n"
        
        section += "System Components:\n"
        for comp in final_stage.components:
            section += f"  [{comp['name']}]\n"
            section += f"    Responsibility: {comp['responsibility']}\n"
        
        section += f"\nKey Modules: {', '.join(final_stage.key_modules)}\n"
        section += f"Data Flow: {final_stage.data_flow}\n"
        section += f"Deployment Model: {multi_stage_arch.deployment_model}\n"
        
        return section
    
    def _format_project_scaffold(self, scaffold_structure) -> str:
        """Format project scaffold structure."""
        section = "=" * 80 + "\n"
        section += "5. PROJECT SCAFFOLD (CODE STRUCTURE)\n"
        section += "=" * 80 + "\n\n"
        
        project_name = scaffold_structure.get("project_name", "ai-system")
        
        section += f"{project_name}/\n"
        for folder in scaffold_structure.get("root_folders", []):
            section += f"├── {folder}/\n"
        
        section += "└── config/\n\n"
        
        section += "Source Structure:\n"
        for folder, desc in scaffold_structure.get("src_structure", {}).items():
            section += f"  • src/{folder}/ - {desc}\n"
        
        section += "\nKey Files:\n"
        for file in scaffold_structure.get("key_files", []):
            section += f"  • {file}\n"
        
        return section
    
    def _format_bootstrap(self, bootstrap_code) -> str:
        """Format bootstrap implementation."""
        section = "=" * 80 + "\n"
        section += "6. BOOTSTRAP IMPLEMENTATION\n"
        section += "=" * 80 + "\n\n"
        
        section += "main.py:\n"
        section += "```python\n"
        section += bootstrap_code.get("main_entry", "")[:300] + "...\n"
        section += "```\n\n"
        
        section += "requirements.txt:\n"
        section += "```\n"
        section += bootstrap_code.get("requirements_txt", "")\n"
        section += "```\n"
        
        return section
    
    def _format_evolution_path(self, evolution_path) -> str:
        """Format evolution path between stages."""
        section = "=" * 80 + "\n"
        section += "7. EVOLUTION PATH\n"
        section += "=" * 80 + "\n\n"
        
        if "stage_1_to_2" in evolution_path:
            section += "Stage 1 → Stage 2 Upgrade:\n"
            section += evolution_path["stage_1_to_2"].get("description", "") + "\n\n"
        
        if "stage_2_to_3" in evolution_path:
            section += "Stage 2 → Stage 3 Upgrade:\n"
            section += evolution_path["stage_2_to_3"].get("description", "") + "\n\n"
        
        return section
    
    def _format_design_assumptions(self, multi_stage_arch) -> str:
        """Format design assumptions."""
        section = "=" * 80 + "\n"
        section += "8. DESIGN ASSUMPTIONS\n"
        section += "=" * 80 + "\n\n"
        
        for i, assumption in enumerate(multi_stage_arch.system_assumptions, 1):
            section += f"{i}. {assumption}\n"
        
        return section

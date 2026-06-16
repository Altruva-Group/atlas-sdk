"""
ProjectGenerator: Generates complete project scaffolds.
"""

import os
from pathlib import Path
from typing import Dict


class ProjectGenerator:
    """Generates project folder structures and initial files."""
    
    def generate_project(
        self,
        project_name: str,
        output_path: str,
        scaffold_structure: Dict,
    ) -> str:
        """
        Generate project scaffold.
        
        Args:
            project_name: Name of the project
            output_path: Where to generate the project
            scaffold_structure: Structure specification
            
        Returns:
            Path to generated project
        """
        
        project_path = Path(output_path) / project_name
        project_path.mkdir(parents=True, exist_ok=True)
        
        # Create folder structure
        for folder in scaffold_structure.get("root_folders", []):
            (project_path / folder).mkdir(exist_ok=True)
        
        # Create src structure
        src_path = project_path / "src"
        src_path.mkdir(exist_ok=True)
        
        for src_folder in scaffold_structure.get("src_structure", {}).keys():
            (src_path / src_folder).mkdir(exist_ok=True)
            # Create __init__.py
            (src_path / src_folder / "__init__.py").touch()
        
        # Create config folder
        (project_path / "config").mkdir(exist_ok=True)
        
        return str(project_path)

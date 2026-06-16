"""
ATLAS SDK - AI System Constructor Framework

A professional framework for generating full AI system architectures 
from user intent, grounded in the evolutionary Lineage of AI systems.

Author: Abdulhakeem Muhammed
License: MIT
"""

__version__ = "0.1.0"
__author__ = "Abdulhakeem Muhammed"
__license__ = "MIT"

from atlas_sdk.core.lineage_mapper import LineageMapper
from atlas_sdk.core.system_classifier import SystemClassifier
from atlas_sdk.generator.system_generator import SystemGenerator
from atlas_sdk.scaffold.project_generator import ProjectGenerator

__all__ = [
    "LineageMapper",
    "SystemClassifier", 
    "SystemGenerator",
    "ProjectGenerator",
]

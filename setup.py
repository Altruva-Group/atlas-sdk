"""
Setup.py for ATLAS-SDK package installation
System Generator for causal AI architectures
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="atlas-sdk",
    version="0.1.0",
    author="Abdulhakeem Muhammed",
    author_email="contact@altruvagroup.io",
    description="ATLAS-SDK: System Generator for causal AI architectures",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/altruva-group/atlas-sdk",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    keywords=["AI", "system-generation", "architecture", "causal-reasoning"],
    entry_points={
        "console_scripts": [
            "atlas-sdk=atlas_sdk.cli:main",
        ],
    },
)

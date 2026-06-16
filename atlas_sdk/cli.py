"""
CLI module: Command-line interface for Atlas SDK.
"""

import argparse
import sys
import json
from pathlib import Path
from atlas_sdk.generator.system_generator import SystemGenerator
from atlas_sdk.utils.logger import setup_logger
from atlas_sdk.utils.validators import validate_input


logger = setup_logger(__name__)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="ATLAS SDK - AI System Constructor Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate fraud detection system
  atlas-sdk generate "fraud detection for transactions"
  
  # Generate with output file
  atlas-sdk generate "customer recommendation engine" -o design.json
  
  # Generate with pretty output
  atlas-sdk generate "medical diagnosis assistant" --pretty
        """,
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Generate command
    gen_parser = subparsers.add_parser(
        "generate",
        help="Generate complete AI system design",
    )
    gen_parser.add_argument(
        "intent",
        help="Natural language description of the system to build",
    )
    gen_parser.add_argument(
        "-o", "--output",
        help="Output file for design (JSON format)",
        default=None,
    )
    gen_parser.add_argument(
        "--pretty",
        action="store_true",
        help="Pretty-print formatted output",
    )
    
    # Info command
    info_parser = subparsers.add_parser(
        "info",
        help="Show system information",
    )
    info_parser.add_argument(
        "topic",
        nargs="?",
        choices=["lineage", "stages"],
        default="lineage",
        help="Information topic",
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    if args.command == "generate":
        generate_system(args)
    elif args.command == "info":
        show_info(args)
    else:
        parser.print_help()
        sys.exit(1)


def generate_system(args):
    """Generate a complete system design."""
    try:
        # Validate input
        validate_input(args.intent)
        
        logger.info(f"Generating AI system design for: {args.intent[:60]}...")
        
        # Initialize generator
        generator = SystemGenerator()
        
        # Generate design
        design = generator.generate(args.intent)
        
        # Output results
        if args.output:
            output_path = Path(args.output)
            
            # Save as JSON
            design_dict = {
                "problem_interpretation": design.problem_interpretation,
                "design_assumptions": design.design_assumptions,
            }
            
            with open(output_path, "w") as f:
                json.dump(design_dict, f, indent=2)
            
            logger.info(f"Design saved to: {output_path}")
        
        # Print formatted output
        if args.pretty or not args.output:
            print("\n" + "=" * 80)
            print(design.formatted_output)
            print("=" * 80 + "\n")
        
        logger.info("System design generation completed successfully.")
        
    except Exception as e:
        logger.error(f"Error generating system design: {str(e)}")
        sys.exit(1)


def show_info(args):
    """Show system information."""
    if args.topic == "lineage":
        from atlas_sdk.lineage import LINEAGE_KNOWLEDGE
        print("\nAI Evolutionary Lineage:")
        print("=" * 80)
        for i, stage_key in enumerate(LINEAGE_KNOWLEDGE["stages"], 1):
            stage = LINEAGE_KNOWLEDGE["stages"][stage_key]
            print(f"\n{i}. {stage['name']} ({stage['era']})")
            print(f"   Description: {stage['description']}")
            print(f"   Key Concepts: {', '.join(stage['key_concepts'])}")
    else:
        print("Available topics: lineage, stages")


if __name__ == "__main__":
    main()

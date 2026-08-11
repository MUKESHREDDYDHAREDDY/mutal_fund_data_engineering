"""
Bluestock Mutual Fund Data Engineering
Master Pipeline

This script runs the main project scripts in sequence.
"""

import os
import sys
import runpy


# Get the project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Scripts folder
SCRIPTS_DIR = os.path.join(PROJECT_ROOT, "scripts")


def run_script(script_name):
    """Run a Python script from the scripts directory."""

    script_path = os.path.join(SCRIPTS_DIR, script_name)

    if not os.path.exists(script_path):
        print(f"ERROR: {script_name} not found.")
        return False

    print("\n" + "=" * 70)
    print(f"RUNNING: {script_name}")
    print("=" * 70)

    try:
        runpy.run_path(script_path, run_name="__main__")
        print(f"\nSUCCESS: {script_name} completed.")
        return True

    except Exception as error:
        print(f"\nERROR while running {script_name}:")
        print(error)
        return False


def main():
    """Run the Bluestock project pipeline."""

    print("=" * 70)
    print("BLUESTOCK MUTUAL FUND DATA ENGINEERING PIPELINE")
    print("=" * 70)

    scripts = [
        "day1_assignment.py",
        "day2_assignment.py",
        "recomender.py"
    ]

    results = {}

    for script in scripts:
        results[script] = run_script(script)

        if not results[script]:
            print("\nPipeline stopped because an error occurred.")
            sys.exit(1)

    print("\n" + "=" * 70)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print("\nExecution Summary:")

    for script, status in results.items():
        print(f"{script}: {'SUCCESS' if status else 'FAILED'}")


if __name__ == "__main__":
    main()
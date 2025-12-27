
"""
cli utility to run the log analyzer
"""
import argparse

def get_cli_args(args=None):
    """
    Docstring for cli_args
    """
    parser = argparse.ArgumentParser(description="Run log analyzer from rge cli")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--file",
        help="input log file to be analyzed"
    )
    group.add_argument(
        "--simulate",
        action="store_true",
        help="simulate log file for analysis"
    )
    args = parser.parse_args(args)
    return args

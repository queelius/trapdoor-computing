#!/usr/bin/env python3
"""Portable CLI; uniquely named analysis modules avoid legacy run import collisions."""
import argparse
from pathlib import Path
from allocation_runner import run_study

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--native',type=Path)
    args=parser.parse_args()
    run_study(args.output,args.native)

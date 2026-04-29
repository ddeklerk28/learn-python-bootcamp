import os
import argparse

parser = argparse.ArgumentParser(description="Line counter")

parser.add_argument("file_name", type=str, help="file to be counted")

args = parser.parse_args()
file = args.file_name

f = open(file, "r")
line_count = len(f.readlines())

print(f"Number of lines: {line_count}")
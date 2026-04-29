import argparse
import os

parser = argparse.ArgumentParser(description="Simple file size calculator")

parser.add_argument("path", type=str, help="folder to return size of")

args = parser.parse_args()

files = os.listdir(args.path)

counter = 0
for file in files:
    counter += os.path.getsize(f"{args.path}/{file}")

print(f"The total size of {args.path} is {counter} bytes")
"""make.fun entry: Sum up 27 November 2026's world news in one image.

The repository holds the finished image as entry.png beside this file.
This program copies it to the output directory as entry.png, exactly
the pattern the starter kit uses. Standard library only, no network.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))
print("wrote", os.path.join(OUT_DIR, "entry.png"))

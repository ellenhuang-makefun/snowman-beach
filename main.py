import os
import shutil

HERE = os.path.dirname(
    os.path.abspath(__file__))
SRC = os.path.join(HERE, "snowman.png")
OUT = os.environ.get(
    "MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(
    SRC, os.path.join(OUT, "entry.png"))

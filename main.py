import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")
shutil.copyfile(SRC, OUT)
print(OUT)

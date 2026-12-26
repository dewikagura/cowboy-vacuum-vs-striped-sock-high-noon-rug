# SPDX-License-Identifier: MIT
"""Copy the wordless standoff picture to the output gate."""
import os, shutil
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(os.path.dirname(__file__), "entry.png"), "/output/entry.png")
print("high-noon standoff ready")

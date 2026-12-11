from pathlib import Path

from build123d import *

model = None

# output boilerplate
output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(parents=True, exist_ok=True)

# export_stl(model, str(output_dir / "model.stl"))

import json
import os
from pathlib import Path

# Use the app folder as the working directory.
BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

# Render does not have a graphical desktop.
os.environ.setdefault("MPLBACKEND", "Agg")

notebook_path = BASE_DIR / "RAIPE_End_to_End_Multi_Agent_Framework.ipynb"

with notebook_path.open("r", encoding="utf-8") as file:
    notebook = json.load(file)

# Run the notebook's code cells in order, stopping after the UI builder.
namespace = {
    "__name__": "raipe_notebook",
    "__file__": str(notebook_path),
}

ui_cell_found = False

for cell in notebook["cells"]:
    if cell.get("cell_type") != "code":
        continue

    source = "".join(cell.get("source", []))
    cell_id = cell.get("id", "unnamed")

    print(f"Running notebook cell: {cell_id}", flush=True)
    exec(compile(source, f"{notebook_path.name}:{cell_id}", "exec"), namespace)

    # Stop before any separately added notebook launch cell.
    if cell_id == "6c95352f":
        ui_cell_found = True
        break

if not ui_cell_found:
    raise RuntimeError("The RAIPE UI builder cell was not found in the notebook.")

demo = namespace.get("raipe_demo")
if demo is None:
    raise RuntimeError("The RAIPE interface could not be built. Check the logs.")

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", "10000")),
    share=False,
    inbrowser=False,
)
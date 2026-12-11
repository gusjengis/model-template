# Modeling project

Blank [build123d](https://build123d.readthedocs.io/en/latest/) project with
live browser preview and STEP/STL export. Dimensions are millimeters.
Tooling lives in the reusable
[cad-env](https://github.com/gusjengis/build123d-env) submodule.

## Start

Requires Linux, Nix with flakes and self-submodule support (tested with Nix 2.34),
and network access for the initial setup. Optional: direnv with nix-direnv and
your shell's direnv hook enabled.

After creating a project from this template and cloning it:

```sh
cd your-project
git submodule update --init --recursive
direnv allow
cad watch model.py
```

Without direnv, run `nix develop`, then `cad watch model.py`.
The browser opens at <http://127.0.0.1:3939>. Save Python files to refresh;
Ctrl-C stops the viewer. Use `--port 3940` when another project uses port 3939.

`model.py` starts blank (`model = None`). Replace it with:

```python
from build123d import Box

model = Box(20, 30, 10)
```

Assign your final shape or assembly to `model`. For the Builder API, use
`model = part.part` after `with BuildPart() as part:`. Keep display and export
side effects out of model files; the commands handle them.

```sh
cad run model.py       # build without a viewer
cad export model.py    # write outputs/model.step and outputs/model.stl
```

Exports overwrite same-named files. Commit outputs when useful. Additional
Python modules can hold parts; preview watches those files too. Point the
commands at another entry file when needed.

## Layout

- `model.py`: blank model entry point.
- `outputs/`: exported CAD files.
- `cad-env/`: shared environment, pinned as a Git submodule.
- `flake.nix`, `flake.lock`, `.envrc`: Nix and direnv entry points.

The environment includes Python 3.12, build123d, OCP Viewer, Ruff, and
basedpyright. Python dependencies install into the project's ignored `.venv`.
Configure your editor to use `.venv/bin/python`.

## Update the environment

```sh
git -C cad-env fetch origin
git -C cad-env checkout origin/main
nix flake update cad-env
git add cad-env flake.lock
git commit -m "chore: update CAD environment"
```

Then run `direnv reload`, or re-enter `nix develop`.

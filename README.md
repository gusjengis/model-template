# 3D Modeling Project Template
Template for quickly starting new modeling projects using my [build123d development environment](https://github.com/gusjengis/build123d-env).

## Setup

### Cloning & Submodules
This includes "/cad-env" (the repo mentioned above) as a submodule, meaning that the build environment will be missing if submodules aren't initialzed.

After creating a repository from this template, clone it with the --recurse-submodules flag:

```sh
git clone --recurse-submodules https://github.com/YOUR-USERNAME/YOUR-PROJECT.git
cd YOUR-PROJECT
```

If you already cloned without the flag, run this from the project directory:

```sh
git submodule update --init --recursive
```

### Environment Activation 
The [Nix](https://github.com/nixos/nix) package manager is required to install and activate the development environment/tools. For Windows users, that means WSL.

Assuming you have Nix installed, and you've enabled the experimental "[nix-command](https://nixos.wiki/wiki/Nix_command)" and "[flakes](https://wiki.nixos.org/wiki/Flakes)" features, you can enter the development environment by navigating to the cloned repo in the terminal and running:

```sh
nix develop
```

This needs to be done every time a new shell enters the repo. If you want the activation to be automatic (it's worth setting up), install [direnv](https://devenv.sh/integrations/direnv/) (or whatever the modern equivalent is, direnv is working just fine for me).

With Nix and direnv installed as described, run 

```sh
direnv allow
```

At this point the environment will activate automatically every time the directory is entered by a shell.

## Use

Once the environment is activated, run 

```sh
cad watch model.py
```

This starts a server and outputs a link to [OCP Viewer](https://marketplace.visualstudio.com/items?itemName=bernhard-42.ocp-cad-viewer). This site will provide a view of the model defined in `./model.py`, it will update every time the file is saved (assuming the code is valid).

Once you open `./model.py` in your editor of choice, and your model view in the browser, you're ready to start modeling. There's some pretty self-explanatory STL output boilerplate at the bottom of `model.py` you can use when you're ready to start outputting files.

See the [build123d documentation](https://build123d.readthedocs.io/en/latest/getting_started/hello_world.html) for further instruction.

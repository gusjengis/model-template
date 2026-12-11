{
  description = "build123d modeling project";

  inputs.self.submodules = true;
  inputs.cad-env.url = "path:./cad-env";

  outputs = { cad-env, ... }: {
    inherit (cad-env) devShells;
  };
}

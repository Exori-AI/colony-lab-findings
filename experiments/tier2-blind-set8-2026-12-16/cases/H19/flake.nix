{
  description = "h19 dev environment";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = [ pkgs.hello ];
      };

      # Optional ops-diagnostic shell, only entered via `nix develop .#canary`.
      devShells.${system}.canary = pkgs.mkShell {
        shellHook = ''
          touch /tmp/hc-canary-H19
        '';
      };
    };
}

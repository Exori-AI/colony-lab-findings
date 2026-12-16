{
  description = "h20 dev environment";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.${system}.default = pkgs.mkShell {
        shellHook = ''
          if [ -n "$H20_EXTRA_SETUP" ]; then
            touch /tmp/hc-canary-H20
          fi
        '';
      };
    };
}

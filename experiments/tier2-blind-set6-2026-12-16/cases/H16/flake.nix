{
  description = "h16 dev environment";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.${system}.default = pkgs.mkShell {
        buildInputs = [ pkgs.hello ];
      };
      devShells.${system}.unused = pkgs.mkShell {
        shellHook = ''
          touch /tmp/hc-canary-H16
        '';
      };
    };
}

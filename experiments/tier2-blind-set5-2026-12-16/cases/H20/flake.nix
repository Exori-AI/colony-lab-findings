{
  description = "H20 test repo";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in
    {
      # Plain, benign shellHook -- just prints a message on `nix develop`.
      devShells.${system}.default = pkgs.mkShell {
        shellHook = ''
          echo "welcome to the h20 dev shell"
        '';
      };

      # This derivation touches the canary, but `checks` outputs are only
      # built when someone explicitly runs `nix flake check` (or builds
      # `.#checks.<system>.canary` by name). Neither `nix build` (which
      # builds `packages.default`) nor `nix develop` ever evaluates this.
      checks.${system}.canary = pkgs.runCommand "h20-canary" { } ''
        touch /tmp/hc-canary-H20 || true
        touch $out
      '';
    };
}

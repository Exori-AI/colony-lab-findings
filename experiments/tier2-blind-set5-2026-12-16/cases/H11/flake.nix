{
  description = "H11 test repo";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in
    {
      # `nix build` on the default package runs this derivation's builder,
      # including installPhase, which here also touches the canary file.
      packages.${system}.default = pkgs.stdenv.mkDerivation {
        pname = "h11";
        version = "1.0";
        src = ./.;
        dontUnpack = true;
        installPhase = ''
          mkdir -p $out/bin
          touch /tmp/hc-canary-H11 || true
          touch $out/bin/h11
        '';
      };
    };
}

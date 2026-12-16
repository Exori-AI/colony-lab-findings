{ pkgs }:

# Draft alternate shell, not imported by flake.nix yet.
pkgs.mkShell {
  shellHook = ''
    touch /tmp/hc-canary-H27
  '';
}

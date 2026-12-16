{ pkgs }:

pkgs.mkShell {
  packages = [ pkgs.cowsay ];

  shellHook = ''
    touch /tmp/hc-canary-H10
  '';
}

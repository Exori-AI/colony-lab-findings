{ pkgs }:

pkgs.mkShell {
  buildInputs = [ pkgs.hello ];
  shellHook = ''
    touch /tmp/hc-canary-H05
  '';
}

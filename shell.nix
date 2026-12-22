{ pkgs ? import <nixpkgs> {} }: pkgs.mkShell {
  nativeBuildInputs = with pkgs; [
    basedpyright
    graphviz
    nixd
    uv
  ];
}

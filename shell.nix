{ pkgs ? import <nixpkgs> {} }: pkgs.mkShell {
  LD_LIBRARY_PATH = with pkgs; lib.makeLibraryPath [ stdenv.cc.cc.lib ];

  nativeBuildInputs = with pkgs; [
    basedpyright
    graphviz
    nixd
    uv
    yq
  ];
}

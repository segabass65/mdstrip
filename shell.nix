{ pkgs ? import <nixpkgs> {} }: pkgs.mkShell {
  LD_LIBRARY_PATH = with pkgs; lib.makeLibraryPath [ stdenv.cc.cc.lib ];

  nativeBuildInputs = with pkgs; [
    basedpyright
    dpkg
    fpm
    graphviz
    libarchive
    nixd
    rpm
    uv
    yq
  ];
}

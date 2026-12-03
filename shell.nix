let
  pkgs = import (builtins.fetchTarball {
    url = "https://github.com/NixOS/nixpkgs/archive/718f670e845328e9c2cecdd832835712b2cbd065.tar.gz";
    sha256 = "0jw6fc1f4p6hnpmnp6c5ga5a0xlfbba5245xnx37m1rcixd43vhi";
  }) {};

  inherit (pkgs) lib;

  python = pkgs.python312;
  poetry = pkgs.poetry;

  # The prebuilt executables in the venv (ruff, and the node behind pyright)
  # link only libgcc_s, libstdc++ and glibc.
  runtimeLibraries = with pkgs; [
    stdenv.cc.cc.lib
    stdenv.cc.libc
  ];
in
pkgs.mkShell {
  packages = with pkgs; [
    cowsay
    gum
    asciinema
    asciinema-agg
    poetry
    python
    osv-scanner
    git
    curl
    rsync
  ];

  NIX_LD = lib.fileContents "${pkgs.stdenv.cc}/nix-support/dynamic-linker";
  NIX_LD_LIBRARY_PATH = lib.makeLibraryPath runtimeLibraries;

  shellHook = ''
    venv="$PWD/.nix-venv"

    export LD_LIBRARY_PATH="${pkgs.stdenv.cc.cc.lib}/lib:''${LD_LIBRARY_PATH:-}"

    if [ ! -d "$venv" ]; then
      echo "Creating Python virtual environment in .nix-venv"
      ${python.interpreter} -m venv "$venv"
    fi

    export VIRTUAL_ENV="$venv"
    export PATH="$venv/bin:$PATH"
  '';
}


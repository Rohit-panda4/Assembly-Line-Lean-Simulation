
{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = with pkgs.python3Packages; [
    simpy
    pandas
    matplotlib
    seaborn
    numpy
    xlsxwriter
    markdown
    requests
    scikit-learn
    imbalanced-learn
  ];
}

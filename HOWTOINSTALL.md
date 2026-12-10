# Install RVEtool for existing NPZ geometry

Clone the repository and install the Python dependencies from its root:

```sh
git clone https://gitlab.bsc.es/csm/rvetool.git
cd rvetool
python3 -m pip install -r requirements.txt
```

Meshing an NPZ and writing Alya inputs requires Gmsh and the `gmsh2alya.pl`
converter from `Utils/user` in an Alya checkout. Install [Gmsh](https://gmsh.info), make both
commands available on `PATH`, and ensure Perl is installed for the converter.
For example, in a POSIX shell, replace these directory paths with yours:

```sh
export PATH="/path/to/gmsh/bin:/path/to/alya/Utils/user:$PATH"
command -v gmsh gmsh2alya.pl perl
```

You can also set `RVE_mesher.gmshBinFile_path` and
`RVE_mesher.gmsh2alya_path` in the YAML to the executable paths on your machine.
Existing NPZ geometry can be used without initializing the private generator
submodule.

See [How to Run RVEtool](HOWTORUN.md) for the bundled example.

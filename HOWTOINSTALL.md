# How to Install RVEtool

## Pre-requisites

*Step 1:* Install Python3.0
- Download [Python](https://www.python.org).
- After its installation, open Terminal (macOS) or Command prompt (Windows) and go to the root of the folder and type the following command:

```pip
python -m pip install -r requirements.txt
```

*Step 2:* Install Gmsh
- Download [Gmsh](https://gmsh.info)  software. 
- Double-click the downloaded file and follow the installation wizard to finish the installation.
- Add this in your `PATH`:
```gmsh
export PATH=`gmsh_path:$PATH
```

## Download RVEtool

To download or clone RVEtool you can do it from the website of the repository or through the command line:

*Step 1:* Download

Using ssh:
```ssh
git@gitlab-internal.bsc.es:csm/rvetool.git
```

Using https:
```https
https://gitlab.bsc.es/csm/rvetool.git
```

*Step 2:* Update submodules

RVEtool uses a specific RVE generator not available as opensource. Source code can be shared with permission from the owner. Submodules are updated with the following command:

```submodule
git submodule update --init --recursive
```
# Pre-requisites

*Step 1:* Install Python3.0
- Download [Python](https://www.python.org).
- After its installation, open Terminal (macOS) or Command prompt (Windows) and go to the root of the folder and type the following command:

```
python -m pip install -r requirements.txt
```

*Step 2:* Install Gmsh
- Download [Gmsh](https://gmsh.info)  software. 
- Double-click the downloaded file and follow the installation wizard to finish the installation.
- Add this in your `PATH`:
```
export PATH=`gmsh_path:$PATH
```

# Download

To download or clone RVEtool you can do it from the website of the repository or through the command line:

Using ssh:
```
git clone git@gitlab.uliege.be:didearot/didearotPrivate/wp4/rvetool.git
```

Using https:
```
git clone https://gitlab.uliege.be/didearot/didearotPrivate/wp4/rvetool.git
```
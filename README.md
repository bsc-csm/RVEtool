<div align="center">
  <img src="img/logo-RVEtool.svg" align="center" alt="RVEtool" height="85px">
  <img src="img/BSC-white.svg" align="center" alt="RVEtool" height="80px">
</div>

# What is RVEtool?

[![Full test-suite coverage](https://gitlab.bsc.es/csm/rvetool/badges/main/coverage.svg?job=pytest%3Afull-coverage)](https://gitlab.bsc.es/csm/rvetool/-/pipelines)

RVEtool is a high-performance modeling package that integrates various tools for meshing and performing finite element analysis (FEA) on micromechanical unit-cells from fiber-reinforced materials. Its primary finite element solver for high-fidelity structural mechanics simulations is Alya multiphysics, designed for large-scale, high-performance computing. Additionally, RVEtool is optimized for generating large-scale synthetic datasets, facilitating the deployment of advanced Artificial Intelligence (AI) models and enabling Uncertainty Quantification Analysis (UQA) when used with the PyCOMPSs parallel computing framework.

The main features of the RVEtool are described [here](DOCUMENTATION.md).

## How to Use RVEtool

* [How to Install RVEtool](HOWTOINSTALL.md)
* [How to Run RVEtool](HOWTORUN.md)

## Run the tests

```sh
python3 -m pip install -r requirements.txt
python3 -m pytest -ra tests/unit
python3 -m pytest -ra tests/examples
```

GitLab CI runs the unit tests first, then the Python-only CLI checks.
Run the full `RVE_0000` integration test locally with Gmsh, Perl, and
`gmsh2alya.pl` from your local Alya checkout on `PATH`. See
[How to Install RVEtool](HOWTOINSTALL.md) for the setup.

The coverage badge reports the full suite, including the `RVE_0000`
integration test. To enable the coverage job in GitLab, assign an approved
shell runner the tag `rvetool-integration` and make Python 3, Gmsh, Perl,
and `gmsh2alya.pl` available on its `PATH`. Then set the project CI/CD
variable `RVE_FULL_COVERAGE` to `true`. The converter can stay in a local
Alya checkout on the runner host.

To generate the same report locally, run:

```sh
python3 -m coverage run -m pytest -ra
python3 -m coverage combine
python3 -m coverage report -m
```

## Build the documentation locally

From the repository root, install the documentation dependencies and serve
the site:

```sh
python3 -m pip install -r docs/requirements.txt
sh docs/stage.sh
python3 -m mkdocs serve
```

Run `sh docs/stage.sh` again after editing the source guides. To check the
site before publishing, run `python3 -m mkdocs build --strict`.

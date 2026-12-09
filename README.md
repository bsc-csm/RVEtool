<div align="center">
  <img src="img/logo-RVEtool.svg" align="center" alt="RVEtool" height="85px">
  <img src="img/BSC-white.svg" align="center" alt="RVEtool" height="80px">
</div>

# What is RVEtool?

RVEtool is a high-performance modeling package that integrates various tools for meshing and performing finite element analysis (FEA) on micromechanical unit-cells from fiber-reinforced materials. Its primary finite element solver for high-fidelity structural mechanics simulations is Alya multiphysics, designed for large-scale, high-performance computing. Additionally, RVEtool is optimized for generating large-scale synthetic datasets, facilitating the deployment of advanced Artificial Intelligence (AI) models and enabling Uncertainty Quantification Analysis (UQA) when used with the PyCOMPSs parallel computing framework.

The main features of the RVEtool are described [here](DOCUMENTATION.md).

## How to Use RVEtool

* [How to Install RVEtool](HOWTOINSTALL.md)
* [How to Run RVEtool](HOWTORUN.md)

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

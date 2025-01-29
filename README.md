<div align="center">
  <img src="img/RVEtool-Logo.png" align="center" alt="RVEtool" height="85px">
  <img src="img/BSC-white.svg" align="center" alt="RVEtool" height="80px">
</div>

# What is RVEtool?

RVEtool is a high-performance modeling package that integrates various tools for meshing and performing finite element analysis (FEA) on micromechanical unit-cells from fiber-reinforced materials. Its primary finite element solver for high-fidelity structural mechanics simulations is Alya multiphysics, designed for large-scale, high-performance computing. Additionally, RVEtool is optimized for generating large-scale synthetic datasets, facilitating the deployment of advanced Artificial Intelligence (AI) models and enabling Uncertainty Quantification Analysis (UQA) when used with the PyCOMPSs parallel computing framework.


## How to Use RVEtool

* [How to Install RVEtool](HOWTOINSTALL.md)
* [How to Run RVEtool](HOWTORUN.md)

## Synthetic data generation

For synthetic data generation the RVEtool can be orchestrated by [PyCOMPSs](https://pypi.org/project/pycompss/) parallel framework. The use of PyCOMPSs allow to perform large-scale Design of Experiments (DoE) when is executed in HPC environments.

## RVEtool modules

  * `RVE_gen`: It requires the use of `.npz` files describing the morphology of the unit-cell.
  * `RVE_mesher`: It uses [Gmsh](https://gmsh.info) as main 2-d and 3-d finite element mesh generator with built-in pre processing capabilities.
  * `RVE_solver`: It uses [Alya multiphysics](https://www.bsc.es/research-development/research-areas/engineering-simulations/alya-high-performance-computational) as the main FEA solver for High-Performance Computing.
  
`RVE_gen` main features:
- Only `.npz` files are supported.
- Description of defects (voids) is supported.

`RVE_mesher` main features (Gmsh):
- 2-d and 3-d meshes with linear quadrilaterals/hexahedron elements.
- Generation of the full Periodic Boundary Conditions (PBCs) based on master-slave nodes (Garoz et al. 2019).
- Coordinates correction at boundary nodes used for PBCs.
- Option to generate zero-thickness cohesive elements between fibers and the matrix.

`RVE_solver` main features (Alya multiphysics):
- Sequential (`ASCII`) format or parallel I/O (`MPIO`).
- Parallel mesh partitioning.
- Iterative solvers for symmetric and unsymmetric matrices.

## Boundary Conditions

The RVEtool has the capability to apply different types of boundary conditions:

- Linear BCs: this method uses the prescription of the deformation gradient as `(F-I)`.
- Periodic BCs: this method uses displacement fluctuations and prescribes the deformation gradient as `(F-I)`. 
- Dirichlet with PBCs: this method is equivalent but requires a specific constraint of faces, edges and nodes to represent a loading case scenario.

## Pre-requisites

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
*Step 3:* Update submodules
RVEtool uses a specific RVE generator not available as opensource. Source code can be shared with permission from the owner. Submodules are updated with the following command:

```
git submodule update --init --recursive
```

## General usage
The repository contains a main file named as `RVEtool.py` which loads a YAML file containing all the user inputs necessary for the generation, meshing and resolution of the micromechanical model. To command to run the RVEtool is:

```
python3 RVEtool.py --exp-file=/examples/job_name.yaml
```

This is an example of the YAML configuration file for the RVEtool preferences:

```yaml

###############################################################################
# RVETool - General preferences
###############################################################################

General:
    JobName: string              # Job name
    output_path: string          # Output directory path
    Machine: string              # Name of the machine to run on
    Cores: integer               # Number of cores to use
    QoS: string                  # Quality of Service for job submission
    Account: string              # Account to charge for the job
    Execution_timeHH: string     # Estimated execution time in hours
    Project: string              # Project name

###############################################################################
# Material properties
###############################################################################

Material:
    Fibre:
        rhof: float              # Fibre density
        E11: float               # Longitudinal Young elastic modulus 
        E22: float               # Transverse Young elastic modulus
        nu12: float              # Poisson's ratio in 1-2 plane   
        nu23: float              # Poisson's ratio in 2-3 plane 
        G12: float               # Shear modulus 
    Matrix:
        rhom: float              # Matrix density
        Elastic:
           E: float              # Matrix Young modulus
           nu: float             # Matrix Poisson's ratio
        Thermal:
           alpha: float          # Matrix expansion coefficient
        Plasticity Harli:
           sigY0: float          # Yielding stress
           H: float              # Isotropic Hardening Modulus
           beta: float           # Hardening ratio (0.0: Isotropic hardening, 1.0: Kinematic hardening)
        Plasticity Melro:
           nup: float            # Plasticity Poisson's ratio 
        Damage Melro:
           YT: float             # Matrix strength in tension
           YC: float             # Matrix strength in compression
           Gc: float             # Matrix fracture energy
    Void:
        rhov: float              # Void density 
        E11v: float              # Void longitudinal modulus 
        E22v: float              # Void transverse modulus 
        nu12v: float             # Void Poisson's ratio in 1-2 plane 
        nu23v: float             # Void Poisson's ratio in 2-3 plane 
        G12v: float              # Void shear modulus 
    Cohesive: 
        rhoc: float              # Cohesive density 
        GIc: float               # Fracture toughness mode I 
        GIIc: float              # Fracture toughness mode II 
        tauI: float              # Mode I cohesive strength 
        tauII: float             # Mode II cohesive strength 
        etaBK: float             # BK law exponent 
        Kp: float                # Penalty stiffness 

###############################################################################
# RVE Generator preferences 
###############################################################################

RVE_gen:
    R_fibre: float               # Fibre average radius [mm]
    R_fibre_STDEV: float         # Standard deviation for fibres [mm]
    
    R_void: float                # Void average radius [mm]
    R_void_STDEV: float          # Standard deviation for voids [mm]
    
    Vol_fibre: float             # Overall fibre volume we wish to obtain
    Vol_voids: float             # Overall void volume we wish to obtain
    
    delta_width: integer         # a = delta_width * 2 * R
    delta_height: integer        # b = delta_height * 2 * R
    
    DISTMIN:                     # Minimum distance multipliers between objects
        - float                  # First value: distance between fibres
        - float                  # Second value: distance between fibre and voids
        - float                  # Third value: distance between voids
    
    cluster_fibres: null         # Option to enable/disable fibre clustering
    
    Max_fibres: integer          # Maximum number of fibres in the RVE
    N_cycles_max: integer        # Maximum number of cycles before restarting
    N_change: integer            # Number of iterations before changing criterion
    
    Error_V_fibres_perc: float   # Maximum allowed error for fibre volume [%]
    Error_V_voids_perc: float    # Maximum allowed error for void volume [%]

    CreateLargerRatio: integer   # Option to multiply RVE (0: no, 1: yes)
    MultipleSizeWidth: integer   # Times to multiply RVE in X direction
    MultipleSizeheight: integer  # Times to multiply RVE in Y direction
    
    Check_Vf: integer            # Option to plot fibre volume fraction (0: no, 1: yes)
    NSquaresY: integer           # Points to create area in Y direction
    NSquaresX: integer           # Points to create area in X direction
    
    kfl_plot: boolean            # Interactive plot option (true or false)

###############################################################################
# RVE Mesher preferences 
###############################################################################

RVE_mesher:
    gmshBinFile_path: string     # Path to `gmsh` binary
    gmsh2alya_path: string       # Path to `gmsh2alya` script
    domain: string               # Meshing domain type ("2D" or "3D")
    h: float                     # In-plane element size
    cohes: boolean               # Enable/disable cohesive elements
    c: float                     # Out-plane thickness (only for 3D)
    nOfLevels: integer           # Number of element through RVE thickness

###############################################################################
# RVE Solver preferences 
###############################################################################

RVE_solver:
    debug: boolean               # Enable/disable debugging
    listloads: list[string]      # List of loads to apply: "11", "22", "33", "23", "13", "12" (material system) or "XX", "YY", "ZZ", "YZ", "XZ", "XY"  (global system).
    nlgeom: boolean              # Enable/disable nonlinear geometry
    BCtype: string               # Boundary condition type ("Periodic", "Linear", "Dirichlet" or "Random")
    TimeIntegration: string      # Time integration scheme ("Static" or "Dynamic")
    matModel: string             # Constitutive model for the matrix ("Elastic", "Harli", "Melro", "Nguyen" )
    eps: float                   # Far-field strain
    tf: float                    # Final time of simulation
    tinc: float                  # Time increment for simulation (time step size)
```

## Existing DoE

RVEtool has also the capability to mesh parts from existing drawings (.npz files) and configure the model through `YAML` file. In order to do that it is important that the folder of experiments have the same name as the one configured in the `YAML` file. For example:

Copy the DoE folder in located in /examples/ named as 'experiments' to the RVEtool root path:
```
cp -r ./examples/experiments .
```

```
python3 RVEdoe.py --doe-path=Full Path/experiments/
```

or

```
python3 RVEdoe.py -d /Full Path/experiments/
```

## Output models

The RVE model generated here referred to as `jobName` is stored in the `output_path` folder. This folder is generated automatically if no exists. The user can define the number of load case scenarios for the RVE `jobName` following the material system (1-2-3) or the global system (x-y-z). The load cases available for 2D and 3D are the following:

2D models:
- Transverse tension (11 componenent)
- Transverse tension (22 componenent)
- In-plane shear (12 component)

3D models:
- Longitudinal tension (11 component)
- Transverse tension (22 componenent)
- Transverse tension (33 componenent) 
- Out-of-plane shear (23 compomnent)
- Out-of-plane shear (13 compomnent) 
- In-plane shear (12 component)

An example of the resulting directory (3D model, four load cases) for the output folder is the following:
```bash
.
rvetool\
      outputs\
            jobName\
               ├──  gen\ is the folder containing the CAD file and info of the RVE generated. 
               ├──  msh\ is the folder containing the mesh files
   │     │     │     ├── jobName.dims.dat 
   │     │     │     ├── jobName.mat.dat
   │     │     │     ├── jobName.fie.dat
   │     │     │     ├── jobName.geo.dat
   │     │     │     ├── jobName.set.dat
   │     │     │     ├── jobName.fix.dat
   │     │     │     ├── jobName.per.dat
   │     │     │     └── ...             
   │     │     ├── jobName-11\ is the longitudinal tension case
   │     │     │     ├── jobName-11.dat
   │     │     │     ├── jobName-11.ker.dat
   │     │     │     ├── jobName-11.dom.dat
   │     │     │     ├── jobName-11.sld.dat
   │     │     │     └── jobName-11.post.alyadat 
   │     │     ├── jobName-22\ is the transverse tension case
   │     │     │     ├── jobName-22.dat
   │     │     │     ├── jobName-22.ker.dat
   │     │     │     ├── jobName-22.dom.dat
   │     │     │     ├── jobName-22.sld.dat
   │     │     │     └── jobName-22.post.alyadat 
   │     │     ├── jobName-12\ is the in-plane shear case
   │     │     │     ├── jobName-12.dat
   │     │     │     ├── jobName-12.ker.dat
   │     │     │     ├── jobName-12.dom.dat
   │     │     │     ├── jobName-12.sld.dat
   │     │     │     └── jobName-12.post.alyadat 
   │     │     └── jobName-23\ is the out-of-plane shear case
   │     │           ├── jobName-23.dat
   │     │           ├── jobName-23.ker.dat
   │     │           ├── jobName-23.dom.dat
   │     │           ├── jobName-23.sld.dat
   │     │           └── jobName-23.post.alyadat 
   │     └── ...
   └── README.md The main readme\
```


## General usage

`RVEtool.py` reads a YAML configuration, meshes existing NPZ geometry, and
writes Alya inputs. Place `<JobName>.npz` next to the YAML, where `JobName`
is set under `General`. Run from the repository root:

```
python3 RVEtool.py --exp-file=[Full path of the RVEtool]/jobName.yaml
```

or

```
python3 RVEtool.py -e [Full path of the RVEtool]/jobName.yaml
```

**Example:** RVE_0000

This example includes its NPZ file in `examples/`. Install the command-line
tools listed in [How to Install RVEtool](HOWTOINSTALL.md), then run:

```
python3 RVEtool.py --exp-file=./examples/RVE_0000.yaml
```

The mesh and six sets of Alya inputs are written to `output/RVE_0000/`.
Run the Alya jobs separately on the target system.

## Existing DoE

RVEtool has also the capability to convert and existing DoE containing existing drawings (.npz files) and `YAML` configuration files. The main file is `RVEdoe.py` and the commands are the following:


```
python3 RVEdoe.py --doe-path=[Full path of the RVEtool]/doe-jobName/
```

or

```
python3 RVEdoe.py -d /[Full path of the RVEtool]/doe-jobName/
```


**Example**: `doe-05samples`
This example can be found in `/examples/` folder.  Note that this example all the `YAML` files has the `output_path: experiments`, so the output configuration files will be placed in a folder with this name.

Copy the example named as `doe-05samples` in the RVEtool root path:

```
cp -r ./examples/doe-05samples .
```

```
python3 RVEdoe.py --doe-path=[Full path of the RVEtool]/doe-05samples/
```

or

```
python3 RVEdoe.py -d /[Full path of the RVEtool]/doe-05samples/
```

A new folder named as `experiments` will be created with all the samples.

## `YAML` configuration file

This is a template of the YAML configuration file for the RVEtool preferences:

```yaml

###############################################################################
# RVETool - General preferences
###############################################################################

General:
    JobName: string              # Job name
    output_path: string          # Output directory path
    Machine: string              # Name of the machine to run on
    Cores: integer               # Number of cores to use
    QoS: string                  # Queue name for job submission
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
        Plasticity Nguyen:
           order: 11
           K: 1434.5     
           G: 10001.909  
           alpha: 3.24
           vp: 0.27
           eta: 58300.0
           p: 0.18
           sigc0: 37.150
           c0: 0.00052
           Hc0: 7.63
           hc: 64.8
           sigt0: 26.748
           t0: 141.8
           Ht0: 0.108
           ht: 9350.3
           hb0: 0.0
           hb1: 0.0
           hb2: 0.0
           K1: 2155.15
           K2: 1104.15
           K3: 0.61
           K4: 64.94
           K5: 1.87
           K6: 132.52
           K7: 3.13
           K8: 0.28
           k1: 15.6
           k2: 156.0
           k3: 1560.0
           k4: 15600.0
           k5: 156000.0
           k6: 1560000.0
           k7: 15600000.0
           k8: 156000000.0
           G1: 50.18
           G2: 30.72
           G3: 0.30
           G4: 1.14
           G5: 78.32
           G6: 2.09
           G7: 3475.95
           G8: 13.76
           g1:  3.38
           g2: 33.8
           g3: 338.0
           g4: 3380.0
           g5: 33800.0
           g6: 338000.0
           g7: 3380000.0
           g8: 33800000.0
    Cohesive: 
        rhoc: float              # Cohesive density 
        GIc: float               # Fracture toughness mode I 
        GIIc: float              # Fracture toughness mode II 
        tauI: float              # Mode I cohesive strength 
        tauII: float             # Mode II cohesive strength 
        etaBK: float             # BK law exponent 
        Kp: float                # Penalty stiffness 
 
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


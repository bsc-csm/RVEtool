## General usage

`RVEtool.py` reads a YAML configuration, meshes existing NPZ geometry, and
writes Alya inputs. Set `RVE_gen.NPZ_name` to the input archive's filename,
including `.npz`. Relative names are resolved from the YAML directory.
If you omit it, RVEtool looks for `<JobName>.npz`, where `JobName` is set
under `General`. Run from the repository root:

```
python3 RVEtool.py --exp-file=[Full path of the RVEtool]/jobName.yaml
```

or

```
python3 RVEtool.py -e [Full path of the RVEtool]/jobName.yaml
```

### RVE_0000 examples

All four configurations set `RVE_gen.NPZ_name: RVE_0000.npz`. Install the
command-line tools listed in [How to Install RVEtool](HOWTOINSTALL.md),
then run any of the following from the repository root.

```
python3 RVEtool.py -e examples/RVE_0000_2d_multi_load.yaml
python3 RVEtool.py -e examples/RVE_0000_2d_separate_load.yaml
python3 RVEtool.py -e examples/RVE_0000_3d_multi_load.yaml
python3 RVEtool.py -e examples/RVE_0000_3d_separate_load.yaml
```

Each configuration writes to `output/<YAML basename>/RVE_0000/`.
The separate-load configurations write one Alya input set per load,
with three sets in 2D and six in 3D. Each multi-load configuration
writes one input set containing a sequence of load states. Run the
Alya jobs separately on the target system.

## Create an NPZ geometry file

The archive describes the rectangular cross-section in the xy-plane.
For a 3D case, RVEtool extrudes this section using `RVE_mesher.c` and
`RVE_mesher.nOfLevels` from the YAML. Save these three case-sensitive keys
with NumPy:

| Key | Format | Meaning |
| --- | --- | --- |
| `a` | Positive numeric scalar | Cell width along `x`, from 0 to `a`. |
| `b` | Positive numeric scalar | Cell height along `y`, from 0 to `b`. |
| `Fibre_pos` | Numeric array of shape `(N, 6)` | One row per circular fibre or periodic image. |

Use rows of the form `[0, x_center, y_center, 0, phase_index, radius]`.
The first and fourth entries are unused by the current mesher. Set
`phase_index` to 0 for the fibre material used in the bundled examples.
The mesher uses `phase_index + 1` as its internal material label for
elements inside that circle, with 0 reserved for the matrix. Use the same
length unit for the cell dimensions, centre coordinates, radii, and the
YAML mesh lengths `h` and `c`.

For example, create a cell with one interior fibre:

```python
import numpy as np

a = b = 0.035
fibres = np.array([[0, 0.0175, 0.0175, 0, 0, 0.003]], dtype=float)
np.savez("SingleFibre.npz", a=a, b=b, Fibre_pos=fibres)
```

Save `SingleFibre.npz` beside your YAML and set `General.JobName` to
`SingleFibre`. You can start from `examples/RVE_0000_3d_separate_load.yaml` for the
remaining settings. The bundled archives contain additional metadata keys
that are unused by the mesher.

For a periodic layout, include a translated copy of any fibre that crosses a
cell edge. For example, a fibre centred at `(0.001, 0.0175)` with radius
`0.003` crosses the left edge. For `a = 0.035`, add a row with centre
`(0.036, 0.0175)` and the same radius and phase index. If a fibre crosses
two adjacent edges, include the two edge translations and the diagonal
translation. RVEtool uses the circle rows supplied in the archive.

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


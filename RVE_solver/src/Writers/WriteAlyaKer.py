#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  This file is part of RVEtool.
#
#  RVEtool is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  RVEtool is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with RVEtool. If not, see <https://www.gnu.org/licenses/>.
#
import math

from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2all_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2_3d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2all_3d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype3and4_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype3and4_3d

def writeAlyaKer(file, lx, ly, iload, listloads, params_mesher, params_solver):
    """
    Alya caseName.ker.dat file
    """
    
    # Check mandatory inputs
    required_params_mesher = ["domain","h"]
    missing = [key for key in required_params_mesher if key not in params_mesher]
    if missing:
        raise ValueError(f"Missing mesher input parameter(s): {', '.join(missing)}")
    required_params_solver = ["tf","tinc","eps"]
    missing = [key for key in required_params_solver if key not in params_solver]
    if missing:
        raise ValueError(f"Missing solver input parameter(s): {', '.join(missing)}")
    
    # Get mandatory inputs
    dim   = str(params_mesher['domain'])
    debug = params_solver['debug']
    tf    = float(params_solver['tf'])
    tinc  = float(params_solver['tinc'])
    eps   = float(params_solver['eps'])
    
    # Optional
    BCtype = params_solver.get('BCtype','Periodic')
    kfl_dama = params_solver.get('kfl_dama', False)
    time_integration = params_solver.get("TimeIntegration", {})
    if not isinstance(time_integration, dict):
        raise TypeError("'TimeIntegration' must be a dictionary")
    scheme = str(time_integration.get("scheme", "Implicit"))

    # Preliminary calculations
    ux    = lx*eps
    uy    = ly*eps
    c     = params_solver.get('c',1.0)
    uz    = c*eps

    stream = open(file, 'w')
    
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    stream.write('  MESH\n')
    stream.write('    MULTIPLICATION\n')
    stream.write('      LEVEL= 0\n')
    stream.write('      ELEMENT_NORMAL_MULTIPLICATION: OFF\n')
    stream.write('      PARALLELIZATION:               GLOBAL\n')
    stream.write('    END_MULTIPLICATION\n')
    stream.write('    SAVE_ELEMENT_DATA_BASE: OFF\n')
    stream.write('    RENUMBERING: NODES, CUTHILL\n')
    if BCtype == 'Linear' or BCtype == 'Standard':
        stream.write('    EXTENDED_GRAPH: ON\n')
        stream.write('    FULL_ROWS: OFF\n')
    stream.write('  END_MESH\n')
    if kfl_dama == True:   
        stream.write('  RESET: ON\n')
        stream.write('    TIME_STEPS= 1\n')
        stream.write('    FACTOR= 0.5\n')
        stream.write('    METHOD\n')
        stream.write('      MODULE:     SOLIDZ\n')
        stream.write('      CRITERION:  ALL_SOLVERS\n')
        stream.write('      PARAMETERS= 1.0\n')
        stream.write('    END_METHOD\n')
        stream.write('  END_RESET\n')
    stream.write('  DISCRETE_FUNCTIONS\n')
    if BCtype == 'Periodic' or BCtype == 'Linear':
        if dim == '2D':
            if iload == -1:
                WriteAlyaKerFuncBCtype1and2all_2d(stream, listloads, tf, tinc, eps)
            else:
                WriteAlyaKerFuncBCtype1and2_2d(stream, scheme, iload, tf, eps)
        elif dim == '3D':
            if iload == -1:
                WriteAlyaKerFuncBCtype1and2all_3d(stream, listloads, tf, tinc, eps)
            else:
                WriteAlyaKerFuncBCtype1and2_3d(stream, scheme, iload, tf, eps)
    elif BCtype == 'Standard' or 'Hybrid':
        if dim == '2D':
            WriteAlyaKerFuncBCtype3and4_2d(stream, scheme, iload, tf, ux, uy)
        else:
            WriteAlyaKerFuncBCtype3and4_3d(stream, scheme, iload, tf, ux, uy, uz)
    stream.write('  END_DISCRETE_FUNCTIONS\n')
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    if debug:
        stream.write('  ON_LAST_MESH\n')
        stream.write('  STEPS= 1\n')
    else:
        stream.write('  ON_LAST_MESH\n')
        stream.write('  STEPS= 1e+6\n')
       #stream.write('  NO_MESH\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')

    stream.close()

#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
# Licensed under the GNU Lesser General Public License, version 3
# or (at your option) any later version.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this program. If not, see
# <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: LGPL-3.0-or-later
#
import math

from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2all_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2_3d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype1and2all_3d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype3and4_2d
from RVE_solver.src.Writers.WriteAlyaKerFunc import WriteAlyaKerFuncBCtype3and4_3d

def writeAlyaKer(file, lx, ly, iload, listloads, params_mesher, params_solver):
    """ Alya caseName.ker.dat file
    """
    # Get inputs
    dim   = str(params_mesher['domain'])
    debug = bool(params_solver['debug'])
    tf    = float(params_solver['tf'])
    tinc  = float(params_solver['tinc'])
    eps   = float(params_solver['eps'])
    
    try:
        BCtype = str(params_solver['BCtype'])
    except:
        BCtype = 'Periodic'
    try:
        kfl_dama = bool(params_solver['kfl_dama'])
    except:
        kfl_dama = False
    ux    = lx*eps
    uy    = ly*eps 
    uz    = float(params_mesher['c'])*eps
    try:
        scheme = str(params_solver['TimeIntegration']['scheme'])
    except:
        scheme = 'Implicit'
        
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
    #if BCtype == 'Linear' or BCtype == 'Standard':
        #stream.write('$  DIRECT_SOLVERS\n')
        #stream.write('$    PHYSICS: MUMPS\n')
        #stream.write('$    COARSE:  MUMPS\n')
        #stream.write('$    RAS:     MUMPS\n')
        #stream.write('$  END_DIRECT_SOLVERS\n')
    if kfl_dama == True:   
        stream.write('  RESET: ON\n')
        stream.write('    TIME_STEPS= 1\n')
        stream.write('    FACTOR= 0.5\n')
        stream.write('    METHOD\n')
        stream.write('      MODULE:     SOLIDZ\n')
        stream.write('      CRITERION:  SOLVER\n')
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

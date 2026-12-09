#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  This file is part of RVEtool.
#
#  RVEtool is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  RVEtool is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with RVEtool. If not, see <https://www.gnu.org/licenses/>.
#
from RVE_mesher.src.Mesher2D.Mesher2D import mesher2D
from RVE_mesher.src.Mesher3D.Mesher3D import mesher3D

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def validate_mesher_params(params):
    required_params_mesher = ["gmshBinFile_path","gmsh2alya_path",'h','domain']
    missing = [key for key in required_params_mesher if key not in params]
    if missing:
        raise ValueError(f"Missing mesher input parameter(s): {', '.join(missing)}")

    domain = params['domain']
    if domain not in ('2D', '3D'):
        raise ValueError(f"Invalid mesher domain {domain!r}. Expected '2D' or '3D'.")


def RVE_msh_start(caseName, mesh_output, gen_output, params):
    validate_mesher_params(params)
    gmshBinFile = params['gmshBinFile_path']
    gmsh2alya   = params['gmsh2alya_path']
    h           = params['h']
    domain      = params['domain']
    c           = params.get('c',1.0)
    nOfLevels   = params.get('nOfLevels',1)
                                 
    if domain =='2D':
        
        mesher2D(caseName, mesh_output, gen_output, gmshBinFile, gmsh2alya, h, params)
        
    elif domain=='3D':
        
        mesher3D(caseName, mesh_output, gen_output, gmshBinFile, gmsh2alya, h, c, nOfLevels, params)
        
    

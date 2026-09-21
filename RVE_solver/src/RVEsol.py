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
import os
import time

from RVE_solver.src.Readers.ReadAlyaMat import readAlyaMat
from RVE_solver.src.Readers.ReadAlyaCha import readAlyaCha
from RVE_solver.src.Readers.ReadAlyaGeo import readAlyaGeo

from RVE_solver.src.Writers.WriteAlyaDat import writeAlyaDat
from RVE_solver.src.Writers.WriteAlyaKer import writeAlyaKer
from RVE_solver.src.Writers.WriteAlyaDom import writeAlyaDom
from RVE_solver.src.Writers.WriteAlyaSld import writeAlyaSld3D
from RVE_solver.src.Writers.WriteAlyaSld import writeAlyaSld2D
from RVE_solver.src.Writers.WriteAlyaPos import writeAlyaPos
from RVE_solver.src.Writers.WriteJob import writeJobNO4, writeJobMN5
from RVE_solver.src.Writers.WritePos import writeScriptPlot, writeScriptPlot2

VERBOSITY = 1

if VERBOSITY == 1:
    def verbosityPrint(str):
        print(str)
else:
    def verbosityPrint(str):
        pass

def RVE_sol_start(file, meshPath, outputPath, iload, listloads,
                  params_mesher,
                  params_solver, params_material, params_job):
    """
    Alya writer files
    """
    
    # Get the start time
    st = time.time()
    
    verbosityPrint('Writing Alya configuration files...')

    if iload == -1:
        dash_iload = ''
    else:
        dash_iload = '-'+iload
    
    writeAlyaDat(os.path.join(outputPath,file+dash_iload+'.dat'), file, dash_iload, params_solver)
    
    nOfMaterials = readAlyaMat(os.path.join(meshPath,file+'.mat.dat'))

    try:
        kfl_coh = bool(params_mesher['cohes'])
    except:
        kfl_coh = False
    
    dim, lx, ly, lz = readAlyaGeo(os.path.join(meshPath,file+'.geo.dat'))
    if dim == 2:
        lz = params_mesher['c']
    le = params_mesher['h']
    
    writeAlyaKer(os.path.join(outputPath,file+dash_iload+'.ker.dat'), lx, ly, iload, listloads, params_mesher, params_solver)
        
    writeAlyaDom(os.path.join(outputPath,file+dash_iload+'.dom.dat'), file, dim, nOfMaterials, kfl_coh, params_solver)

    if dim == 2:
        writeAlyaSld2D(os.path.join(outputPath,file+dash_iload+'.sld.dat'), file, dash_iload, kfl_coh, nOfMaterials, iload, lx, ly, lz, le, params_solver['debug'], params_solver, params_material, params_job)

    else:
        writeAlyaSld3D(os.path.join(outputPath,file+dash_iload+'.sld.dat'), file, dash_iload, kfl_coh, nOfMaterials, iload, lx, ly, lz, le, params_solver['debug'], params_solver, params_material, params_job)

    # Get job setup
    try:
        totalCPUTimeInHours = params_job['Execution_timeHH']
    except:
        totalCPUTimeInHours = '02'
    try:
        account = params_job['Account']
    except:
        account = 'bsc21'
    try:
        queueName = params_job['QoS']
    except:
        queueName = 'gp_debug'
    try:
        CPUS = params_job['Cores']
    except:
        CPUS = 112
    try:
        machine = params_job['Machine']
    except:
        machine = 'MareNostrum5'
    try:
        eps  = float(params_solver['eps'])
    except ValueError:
        print('Far-field strain value (eps) not defined!')
        
    # Run Job writer
    #if machine == "MareNostrum5":
    #    writeJobMN5(os.path.join(outputPath, "jobMN5.sh"), file+dash_iload, totalCPUTimeInHours, queueName, CPUS, account)
    #elif machine == 'Nord4':
    #    writeJobNO4(os.path.join(outputPath, "jobNO4.sh"), file+dash_iload, totalCPUTimeInHours, queueName, CPUS, account)
    #else:
    #    print('Machine not recognised!')
    writeJobNO4(os.path.join(outputPath, "jobNO4.sh"), file+dash_iload, totalCPUTimeInHours, queueName, CPUS, account)
    writeJobMN5(os.path.join(outputPath, "jobMN5.sh"), file+dash_iload, totalCPUTimeInHours, queueName, CPUS, account)
    
    # Plot writer
    writeScriptPlot( os.path.join(outputPath, "plot_x-e.p"), file+dash_iload, dash_iload, eps)
    writeScriptPlot2(os.path.join(outputPath, "plot_s-e.p"), file+dash_iload, dash_iload, eps)

    writeAlyaPos(os.path.join(outputPath,file+dash_iload+'.post.alyadat'))

    # Get the end time
    et = time.time()

    # Get the execution time
    elapsed_time = et - st
    
    if VERBOSITY == 1:
        print('Execution time:', round(elapsed_time,2), 'seconds')

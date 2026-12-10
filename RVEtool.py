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
import os
import shutil
import yaml
import argparse

from RVE_mesher.src import RVEmsh
from RVE_solver.src import RVEsol

def runRVEtool(parameters_file):
    # Load configuration file
    with open(parameters_file, 'r') as f:
        params = yaml.safe_load(f)

    print(parameters_file)
    # Case Name
    JobName = params['General']['JobName']
    RVEmsh.validate_mesher_params(params['RVE_mesher'])
    geometry = params.get('RVE_gen', {})
    if not geometry.get('NPZfile', True):
        raise ValueError('RVEtool requires an existing NPZ geometry. Set RVE_gen.NPZfile to true.')

    input_dir = os.path.dirname(os.path.abspath(parameters_file))
    npz_name = JobName + '.npz'
    npz_source = os.path.join(input_dir, geometry.get('NPZ_name', npz_name))
    if not os.path.isfile(npz_source):
        # RVEdoe stages the geometry in this directory before calling RVEtool.
        staged_source = os.path.join(input_dir, JobName, 'gen', npz_name)
        if 'NPZ_name' in geometry or not os.path.isfile(staged_source):
            raise FileNotFoundError(f'RVE geometry file not found: {npz_source}')
        npz_source = staged_source

    # Output folder to store gen, msh and solve of given case
    outputPath = params['General']['output_path']

    # Subforlders of gen, msh and solve
    gen_output   = os.path.join(outputPath, JobName, 'gen')
    mesh_output  = os.path.join(outputPath, JobName, 'msh')
    solve_output = os.path.join(outputPath, JobName)

    # Check if directory exists. If not create.
    for dir in [gen_output, mesh_output, solve_output]:
        if not os.path.isdir(dir):
            os.makedirs(dir, exist_ok=True)

    # Stage the existing geometry for the mesher.
    npz_destination = os.path.join(gen_output, npz_name)
    if not os.path.exists(npz_destination) or not os.path.samefile(npz_source, npz_destination):
        shutil.copy(npz_source, npz_destination)
    
    # RVE mesher
    #-------------------------------------------------------------------
    RVEmsh.RVE_msh_start(JobName, mesh_output, gen_output, params['RVE_mesher'])

    # RVE solver
    #-------------------------------------------------------------------
    listloads = params['RVE_solver']['listloads']
    try:
        multiStep = bool(params['RVE_solver']['multiStep'])
    except:
        multiStep = False
    if not multiStep:
        # Create load case scenarios
        for iload in params['RVE_solver']['listloads']:
            outputPath = os.path.join(solve_output, JobName+'-'+iload)
            if params['RVE_mesher']['domain'] == '2D' and iload in ['11','22','12','XX','YY','XY']:
                if not os.path.exists(outputPath):
                    os.makedirs(outputPath)
                # Run Alya writer
                RVEsol.RVE_sol_start(JobName, mesh_output, outputPath, iload, listloads,
                                     params['RVE_mesher'],
                                     params['RVE_solver'], params['Material'], params['General'])
            elif params['RVE_mesher']['domain'] == '3D':
                if not os.path.exists(outputPath):
                    os.makedirs(outputPath)
                # Run Alya writer
                RVEsol.RVE_sol_start(JobName, mesh_output, outputPath, iload, listloads,
                                     params['RVE_mesher'],
                                     params['RVE_solver'], params['Material'], params['General'])
    else:
        # No load folder (multistep simulation)
        outputPath = solve_output
        iload = -1
        if params['RVE_mesher']['domain'] == '2D':
            if not os.path.exists(outputPath):
                os.makedirs(outputPath)
            # Run Alya writer
            RVEsol.RVE_sol_start(JobName, mesh_output, outputPath, iload, listloads,
                                 params['RVE_mesher'],
                                 params['RVE_solver'], params['Material'], params['General'])
        elif params['RVE_mesher']['domain'] == '3D':
            if not os.path.exists(outputPath):
                os.makedirs(outputPath)
            # Run Alya writer
            RVEsol.RVE_sol_start(JobName, mesh_output, outputPath, iload, listloads,
                                 params['RVE_mesher'],
                                 params['RVE_solver'], params['Material'], params['General'])
        
        
if __name__=='__main__':

    RVEtool_parser = argparse.ArgumentParser(description="Run RVEtool from configuration file")
    RVEtool_parser.add_argument('-e', '--exp-file', type=str, required=True, help="Specify the configuration file path")
    args = RVEtool_parser.parse_args()
    exp_file = args.exp_file
    if os.path.exists(exp_file):
        print(f"The provided experiment file path is: {exp_file}")
    else:
        print(f"Error: The experiment {exp_file} does not exist.")
        exit(1)

    # Run program
    runRVEtool(exp_file)    

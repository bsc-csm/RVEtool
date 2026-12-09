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
import re
import glob
import shutil
import argparse

def runRVEtool_from_existing_doe(dataset_folder):
    import RVEtool
    # Prepare folder structure from existing RVE drawing 
    for filename in os.listdir(dataset_folder):
        file_path = os.path.join(dataset_folder, filename)
        # Check if yaml file exists
        if os.path.isfile(file_path) and filename.endswith('.yaml'):
            file_name_without_ext = os.path.splitext(filename)[0]
            # Create 1st level subfolder
            subfolder_path = os.path.join(dataset_folder, file_name_without_ext)
            os.makedirs(subfolder_path, exist_ok=True)
            # Create 2n level sufolder (gen)
            gen_subfolder_path = os.path.join(subfolder_path, "gen")
            os.makedirs(gen_subfolder_path, exist_ok=True)
            npz_file_name = file_name_without_ext + '.npz'
            npz_file_path = os.path.join(dataset_folder, npz_file_name)
            if os.path.isfile(npz_file_path):
                shutil.move(npz_file_path, os.path.join(gen_subfolder_path, npz_file_name))

    # Run RVEtool from existing DoE
    os.chdir(dataset_folder)
    for job_name in glob.glob('*.yaml'):
        number = re.search(r'\d+', job_name.rstrip('/')).group()
        job_name_without_ext = os.path.splitext(job_name)[0]
        parameters_file = os.path.join(dataset_folder, job_name)
        # Run program
        os.chdir(dataset_folder+'../')
        RVEtool.runRVEtool(parameters_file)
        
    return

if __name__=='__main__':

    RVEtool_parser = argparse.ArgumentParser(description="Run RVEtool from existing DoE.")
    RVEtool_parser.add_argument('-d', '--doe-path', type=str, required=True, help="Specify the DOE path")
    args = RVEtool_parser.parse_args()
    doe_path = args.doe_path
    if os.path.exists(doe_path):
        print(f"The provided DoE path is: {doe_path}")
    else:
        print(f"Error: The path {doe_path} does not exist.")
        
    # Run program
    runRVEtool_from_existing_doe(doe_path)

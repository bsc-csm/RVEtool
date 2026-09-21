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
import os
import yaml
import glob

# Function to swap nu12 and G12 values inside the 'Fibre' section of 'Material'
def swap_values(data):
    try:
        # Ensure 'Material' and 'Fibre' keys exist in the data
        fibre_data = data['Material']['Fibre']

        # Check for the existence of 'nu12' and 'G12' in the 'Fibre' dictionary
        if 'nu12' in fibre_data and 'G12' in fibre_data:
            # Swap the values of nu12 and G12
            print(f"Before swap - nu12: {fibre_data['nu12']}, G12: {fibre_data['G12']}")
            fibre_data['nu12'], fibre_data['G12'] = fibre_data['G12'], fibre_data['nu12']
            print(f"After swap - nu12: {fibre_data['nu12']}, G12: {fibre_data['G12']}")
        else:
            print("nu12 or G12 not found in the 'Fibre' section!")
    except KeyError as e:
        print(f"Key error: {e}. Could not find the necessary sections in the YAML file!")
    return data

# Function to process a single YAML file
def process_yaml_file(file_path):
    print(f"Processing file: {file_path}")
    
    # Step 1: Read the YAML file
    try:
        with open(file_path, 'r') as file:
            data = yaml.safe_load(file)  # Load the YAML file
            print(f"Original data: {data}")
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return
    
    # Step 2: Swap nu12 and G12 in the Fibre section
    if isinstance(data, dict):
        data = swap_values(data)
    else:
        print(f"Data in {file_path} is not a valid dictionary.")
        return
    
    # Step 3: Write the modified data back to the YAML file
    try:
        with open(file_path, 'w') as file:  # Open in write mode to overwrite the file
            yaml.safe_dump(data, file, default_flow_style=False)
            print(f"Successfully saved: {file_path}")
    except Exception as e:
        print(f"Error writing to {file_path}: {e}")

# Function to process all YAML files in a folder
def process_folder(folder_path):
    # Get a list of all YAML files in the folder
    yaml_files = glob.glob(os.path.join(folder_path, '*.yaml'))
    
    if not yaml_files:
        print("No YAML files found in the folder.")
    else:
        for yaml_file in yaml_files:
            process_yaml_file(yaml_file)

# Main script
if __name__ == "__main__":
    folder_path = "/Users/gguillam/BSC/rvetool/10-rve-mesh-generation-from-existing-npz-files/experiments-test"  # Replace with the path to your folder
    process_folder(folder_path)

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

def readAlyaMat(input_filename):
    extracted_data = []
    
    with open(input_filename, 'r') as infile:
        for line in infile:
            # Skip header and footer lines
            if line.startswith("MATERIALS") or line.startswith("END_MATERIALS"):
                continue
            
            # Split the line into columns
            columns = line.split()
            
            # Ensure there are at least two columns
            if len(columns) >= 2:
                extracted_data.append((int(columns[0]), int(columns[1])))

    return extracted_data

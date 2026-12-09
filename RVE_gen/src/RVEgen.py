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

def RVE_gen_start(JobName, gen_output, input_file_path, params):


    if params['NPZfile']:
        print('Reading from existing files ...')
        NPZfilePath = os.path.join(input_file_path, JobName + '.npz')
        shutil.copy(NPZfilePath, gen_output)
    else:
        print('RVE generator: XXX ...')

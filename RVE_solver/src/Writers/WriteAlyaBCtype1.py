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
def WriteAlyaBCtype1_2d(stream):
    
    stream.write('  PARAMETERS\n')
    stream.write('    DISPLACEMENT_GRADIENT: PERIODIC, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('  CODES, NODES\n')
    stream.write('    1 & 3 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 4 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 3 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 4 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_CODES\n')
    
def WriteAlyaBCtype1_3d(stream):
    
    stream.write('  PARAMETERS\n')
    stream.write('    DISPLACEMENT_GRADIENT: PERIODIC, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('  CODES, NODES\n')
    stream.write('    1 & 3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_CODES\n')

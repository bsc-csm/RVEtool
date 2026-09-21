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
def WriteAlyaBCtype4_3d(stream,iload):
    stream.write('  CODES, NODES\n')
    if iload == '11' or iload == 'ZZ':
        # Longitudinal tension in ZZ
        stream.write('            5 001 0.0 0.0 0.0\n')
        stream.write('        1 & 5 001 0.0 0.0 0.0\n')
        stream.write('        2 & 5 001 0.0 0.0 0.0\n')
        stream.write('        3 & 5 001 0.0 0.0 0.0\n')
        stream.write('        4 & 5 001 0.0 0.0 0.0\n')
        stream.write('    1 & 3 & 5 001 0.0 0.0 0.0\n')
        stream.write('    1 & 4 & 5 001 0.0 0.0 0.0\n')
        stream.write('    2 & 3 & 5 001 0.0 0.0 0.0\n')
        stream.write('    2 & 4 & 5 001 0.0 0.0 0.0\n')
        stream.write('            6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        1 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        2 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        3 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        4 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('    1 & 3 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('    1 & 4 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('    2 & 3 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('    2 & 4 & 6 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
    elif iload == '22' or iload == 'XX':
        # Transverse tension in XX
        stream.write('            1 100 0.0 0.0 0.0\n')
        stream.write('        3 & 1 100 0.0 0.0 0.0\n')
        stream.write('        4 & 1 100 0.0 0.0 0.0\n')        
        stream.write('        5 & 1 100 0.0 0.0 0.0\n')
        stream.write('        6 & 1 100 0.0 0.0 0.0\n')
        stream.write('    3 & 5 & 1 100 0.0 0.0 0.0\n')
        stream.write('    3 & 6 & 1 100 0.0 0.0 0.0\n')
        stream.write('    4 & 5 & 1 100 0.0 0.0 0.0\n')
        stream.write('    4 & 6 & 1 100 0.0 0.0 0.0\n')
        stream.write('            2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        3 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        4 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        5 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        6 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    3 & 5 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    3 & 6 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    4 & 5 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    4 & 6 & 2 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
    elif iload == '33' or iload == 'YY':
        # Transverse tension in YY
        stream.write('            3 010 0.0 0.0 0.0\n')
        stream.write('        1 & 3 010 0.0 0.0 0.0\n')
        stream.write('        2 & 3 010 0.0 0.0 0.0\n')
        stream.write('        5 & 3 010 0.0 0.0 0.0\n')
        stream.write('        6 & 3 010 0.0 0.0 0.0\n')
        stream.write('    1 & 5 & 3 010 0.0 0.0 0.0\n')
        stream.write('    1 & 6 & 3 010 0.0 0.0 0.0\n')
        stream.write('    2 & 5 & 3 010 0.0 0.0 0.0\n')
        stream.write('    2 & 6 & 3 010 0.0 0.0 0.0\n')
        stream.write('            4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        1 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        2 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        5 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        6 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    1 & 5 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    1 & 6 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    2 & 5 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    2 & 6 & 4 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
    elif iload == '23' or iload == 'XY':
        # Transverse shear
        stream.write('          1 010 0.0 0.0 0.0\n') 
        stream.write('      5 & 1 010 0.0 0.0 0.0\n') 
        stream.write('      6 & 1 010 0.0 0.0 0.0\n') 
        stream.write('          3 100 0.0 0.0 0.0\n')
        stream.write('      1 & 3 110 0.0 0.0 0.0\n') 
        stream.write('      5 & 3 100 0.0 0.0 0.0\n') 
        stream.write('      6 & 3 100 0.0 0.0 0.0\n') 
        stream.write('  1 & 5 & 3 110 0.0 0.0 0.0\n') 
        stream.write('  1 & 6 & 3 110 0.0 0.0 0.0\n') 
        stream.write('          4 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('      1 & 4 110 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n') 
        stream.write('      5 & 4 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')  
        stream.write('      6 & 4 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')  
        stream.write('  1 & 5 & 4 110 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')  
        stream.write('  1 & 6 & 4 110 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('          2 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('      3 & 2 110 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n') 
        stream.write('      4 & 2 110 1.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UXY\n') 
        stream.write('      5 & 2 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n') 
        stream.write('      6 & 2 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n') 
        stream.write('  3 & 5 & 2 110 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n') 
        stream.write('  3 & 6 & 2 110 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n') 
        stream.write('  4 & 5 & 2 110 1.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UXY\n') 
        stream.write('  4 & 6 & 2 110 1.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UXY\n')
    elif iload == '13' or iload == 'YZ':
        # Transverse pure shear
        stream.write('            3 001 0.0 0.0 0.0\n')
        stream.write('        1 & 3 001 0.0 0.0 0.0\n')
        stream.write('        2 & 3 001 0.0 0.0 0.0\n') 
        stream.write('        5 & 3 011 0.0 0.0 0.0\n') 
        stream.write('    2 & 5 & 3 011 0.0 0.0 0.0\n') 
        stream.write('    1 & 5 & 3 111 0.0 0.0 0.0\n')
        stream.write('            5 010 0.0 0.0 0.0\n')
        stream.write('        1 & 5 010 0.0 0.0 0.0\n')
        stream.write('        2 & 5 010 0.0 0.0 0.0\n')
        stream.write('            4 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        1 & 4 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        2 & 4 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n') 
        stream.write('        5 & 4 011 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')  
        stream.write('    1 & 5 & 4 011 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')  
        stream.write('    2 & 5 & 4 011 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('            6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        1 & 6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        2 & 6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        3 & 6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('        4 & 6 011 0.0 1.0 1.0, DISCRETE_FUNCTIONS= F_UYZ\n')
        stream.write('    1 & 3 & 6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    1 & 4 & 6 011 0.0 1.0 1.0, DISCRETE_FUNCTIONS= F_UYZ\n')
        stream.write('    2 & 3 & 6 010 0.0 1.0 0.0, DISCRETE_FUNCTIONS= F_UYY\n')
        stream.write('    2 & 4 & 6 011 0.0 1.0 1.0, DISCRETE_FUNCTIONS= F_UYZ\n') 
    elif iload == '12' or iload == 'XZ':
        # In-plane pure shear
        stream.write('            1 001 0.0 0.0 0.0\n')
        stream.write('        3 & 1 001 0.0 0.0 0.0\n')
        stream.write('        4 & 1 001 0.0 0.0 0.0\n')
        stream.write('        5 & 1 101 0.0 0.0 0.0\n')      
        stream.write('    5 & 3 & 1 111 0.0 0.0 0.0\n')
        stream.write('    5 & 4 & 1 101 0.0 0.0 0.0\n')
        stream.write('            5 100 0.0 0.0 0.0\n')
        stream.write('        3 & 5 100 0.0 0.0 0.0\n')
        stream.write('        4 & 5 100 0.0 0.0 0.0\n')
        stream.write('            2 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        3 & 2 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        4 & 2 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('        5 & 2 001 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')        
        stream.write('    5 & 3 & 2 101 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('    5 & 4 & 2 101 0.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UZZ\n')
        stream.write('            6 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        1 & 6 101 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        2 & 6 101 1.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UXZ\n')
        stream.write('        3 & 6 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('        4 & 6 100 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    1 & 3 & 6 101 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    1 & 4 & 6 101 1.0 0.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
        stream.write('    2 & 3 & 6 101 1.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UXZ\n')
        stream.write('    2 & 4 & 6 101 1.0 0.0 1.0, DISCRETE_FUNCTIONS= F_UXZ\n')
        
    stream.write('  END_CODES\n')

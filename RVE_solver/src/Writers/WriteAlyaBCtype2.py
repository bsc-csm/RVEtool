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
def WriteAlyaBCtype2_2d(stream,iload):
    stream.write('  PARAMETERS\n')
    stream.write('    DISPLACEMENT_GRADIENT: LINEAR, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('  CODES, NODES\n')
    if iload == '11' or iload == '22' or iload == 'XX' or iload == 'YY' or iload == '11c' or iload == '22c' or iload == 'XXc' or iload == 'YYc':
        stream.write('            1 10 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 10 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 01 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 01 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    elif iload == '12' or iload == 'XY':
        stream.write('            1 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('        1 & 3 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('        1 & 4 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('        2 & 3 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('        2 & 4 11 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_CODES\n')
    
def WriteAlyaBCtype2_3d(stream,iload):
    stream.write('  PARAMETERS\n')
    stream.write('    DISPLACEMENT_GRADIENT: LINEAR, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('  CODES, NODES\n')
    if iload == '11' or iload == 'ZZ' or iload == '22' or iload == 'XX' or iload == '33' or iload == 'YY':
        stream.write('            1 100 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 100 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 010 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 010 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            5 001 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            6 001 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 3 110 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 4 110 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 5 101 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 6 101 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 3 110 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 4 110 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 5 101 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 6 101 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 5 011 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 6 011 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')   
        stream.write('        4 & 5 011 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        4 & 6 011 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    elif iload == '23' or iload == 'XY':
        stream.write('            1 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            5 001 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            6 001 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')   
        stream.write('        4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    elif iload == '13' or iload == 'YZ':
        stream.write('            1 100 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 100 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')   
        stream.write('        4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    elif iload == '12' or iload == 'XZ':
        stream.write('            1 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            2 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            3 010 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            4 010 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('            6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        1 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 3 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 4 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        2 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')   
        stream.write('        4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
        stream.write('        4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    1 & 4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 3 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 3 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 4 & 5 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('    2 & 4 & 6 111 0.0 0.0 0.0, DISCRETE_FUNCTIONS= DGRAD\n')
    stream.write('  END_CODES\n')

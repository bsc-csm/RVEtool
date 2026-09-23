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
import math

def WriteAlyaKerFuncBCtype1and2_2d(stream, scheme, iload, tf, eps):

    if iload == '11' or iload == 'XX' or iload == '11c' or iload == 'XXc':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0\n')
        if iload == '11' or iload == 'XX':
            stream.write(f'        {tf:1.5f}  {eps:1.5e} 0.0 0.0 0.0\n')
        elif iload == '11c' or iload == 'XXc':
            stream.write(f'        {tf:1.5f}  {-eps:1.5e} 0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '22' or iload == 'YY' or iload == '22c' or iload == 'YYc':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0\n')
        if iload == '22' or iload == 'YY':
            stream.write(f'        {tf:1.5f}  0.0 0.0 0.0 {eps:1.5e}\n')
        elif iload == '22c' or iload == 'YYc':
            stream.write(f'        {tf:1.5f}  0.0 0.0 0.0 {-eps:1.5e}\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '12p' or iload == 'XYp':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f}  0.0 {eps:1.5e} {eps:1.5e} 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '12s' or iload == 'XYs':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f}  0.0 {eps:1.5e} 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    else:
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
        stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0\n')
        stream.write('        INCLUDE ./random_path.txt\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
        print('NOT PROGRAMMED!')
        exit()

def WriteAlyaKerFuncBCtype1and2all_2d(stream, listloads, tf, tinc, eps):

    stream.write('    TOTAL_NUMBER= 1\n')
    stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 4\n')
    stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write(f'        {len(listloads)+1}\n')
    stream.write('        0.0  0.0 0.0 0.0 0.0\n')
    tm = 0.
    for iload in listloads:
        if iload == '11' or iload == 'XX' or iload == '11c' or iload == 'XXc':
            stream.write(f'        {tm:1.5f}  {eps:1.5e} 0.0 0.0 0.0\n')
        elif iload == '22' or iload == 'YY' or  iload == '22' or iload == 'YY':
            stream.write(f'        {tm:1.5f}  0.0 0.0 0.0 {eps:1.5e}\n')
        elif iload == '12p' or iload == 'XYp':
            stream.write(f'        {tm:1.5f}  0.0 {eps:1.5e} {eps:1.5e} 0.0\n')
        elif iload == '12s' or iload == 'XYs':
            stream.write(f'        {tm:1.5f}  0.0 {eps:1.5e} 0.0 0.0\n')
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')

    
def WriteAlyaKerFuncBCtype1and2_3d(stream, scheme, iload, tf, eps):

    if iload == '11' or iload == 'ZZ' or iload == '11c' or iload == 'ZZc':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        if iload == '11' or iload == 'ZZ':
            stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 {eps:1.5e}\n')
        elif iload == '11c' or iload == 'ZZc':
            stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 {-eps:1.5e}\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '22' or iload == 'XX' or iload == '22c' or iload == 'XXc':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        if iload == '22' or iload == 'XX':
            stream.write(f'        {tf:1.5f} {eps:1.5e} 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        elif iload == '22c' or iload == 'XXc':
            stream.write(f'        {tf:1.5f} {-eps:1.5e} 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '33' or iload == 'YY' or iload == '33c' or iload == 'YYc':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        if iload == '33' or iload == 'YY':
            stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 {eps:1.5e} 0.0  0.0 0.0 0.0\n')
        elif iload == '33c' or iload == 'YYc':
            stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 {-eps:1.5e} 0.0  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '23p' or iload == 'XYp' or iload == '23':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f} 0.0 {eps:1.5e} 0.0  {eps:1.5e} 0.0 0.0  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '23s' or iload == 'XYs':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f} 0.0 {eps:1.5e} 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '13p' or iload == 'YZp' or iload == '13':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 0.0 {eps:1.5e}  0.0 {eps:1.5e} 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '13s' or iload == 'YZs':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f} 0.0 0.0 0.0  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '12p' or iload == 'XZp' or iload == '12':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0   0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f}  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0  {eps:1.5e} 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    elif iload == '12s' or iload == 'XZs':
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        if scheme == 'Explicit':
            stream.write('      TIME_SHAPE: SMOOTH\n')
        else:
            stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0   0.0 0.0 0.0\n')
        stream.write(f'        {tf:1.5f}  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0  0.0 0.0 0.0\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
    else:
        stream.write('    TOTAL_NUMBER= 1\n')
        stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
        stream.write('      TIME_SHAPE: LINEAR\n')
        stream.write('      SHAPE_DEFINITION\n')
        stream.write('        2\n')
        stream.write('        0.0  0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0\n')
        stream.write('        INCLUDE ./random_path.txt\n')
        stream.write('      END_SHAPE_DEFINITION\n')
        stream.write('    END_FUNCTIONS\n')
        print('NOT PROGRAMMED!')
        exit()

def WriteAlyaKerFuncBCtype1and2all_3d(stream, listloads, tf, tinc, eps):

    stream.write('    TOTAL_NUMBER= 1\n')
    stream.write('    FUNCTIONS=  DGRAD, DIMENSIONS= 9\n')
    stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write(f'        {len(listloads)+1}\n')
    stream.write('        0.0  0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
    tm = 0.
    for iload in listloads:
        tm = tm + tinc
        if iload == '11' or iload == 'ZZ':
            stream.write(f'        {tm:1.5f} 0.0 0.0 0.0  0.0 0.0 0.0  0.0 0.0 {eps:1.5e}\n')
        elif iload == '22' or iload == 'XX':
            stream.write(f'        {tm:1.5f} {eps:1.5e} 0.0 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        elif iload == '33' or iload == 'YY':
            stream.write(f'        {tm:1.5f} 0.0 0.0 0.0  0.0 {eps:1.5e} 0.0  0.0 0.0 0.0\n')
        elif iload == '23p' or iload == 'XYp' or iload == '23':
            stream.write(f'        {tm:1.5f} 0.0 {eps:1.5e} 0.0  {eps:1.5e} 0.0 0.0  0.0 0.0 0.0\n')
        elif iload == '23s' or iload == 'XYs':
            stream.write(f'        {tm:1.5f} 0.0 {eps:1.5e} 0.0  0.0 0.0 0.0  0.0 0.0 0.0\n')
        elif iload == '13p' or iload == 'YZp' or iload == '13':
            stream.write(f'        {tm:1.5f} 0.0 0.0 0.0  0.0 0.0 {eps:1.5e}  0.0 {eps:1.5e} 0.0\n')
        elif iload == '13s' or iload == 'YZs':
            stream.write(f'        {tm:1.5f} 0.0 0.0 0.0  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0\n')
        elif iload == '12p' or iload == 'XZp' or iload == '12':
            stream.write(f'        {tm:1.5f}  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0  {eps:1.5e} 0.0 0.0\n')
        elif iload == '12s' or iload == 'XZs':
            stream.write(f'        {tm:1.5f}  0.0 0.0 {eps:1.5e}  0.0 0.0 0.0  0.0 0.0 0.0\n')
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
                
def WriteAlyaKerFuncBCtype3and4_2d(stream, scheme, iload, tf, ux, uy):
    
    stream.write('    TOTAL_NUMBER= 3\n')
    stream.write('    FUNCTIONS=  F_UXX, DIMENSIONS= 2\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  {ux:1.5e} 0.0\n') # Transverse tension 11
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UYY, DIMENSIONS= 2\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  0.0 {uy:1.5e}\n') # Transverse tension 22
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UXY, DIMENSIONS= 2\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  {math.sin(math.pi/4.)*ux:1.5e} {math.sin(math.pi/4.)*ux:1.5e}\n') # Shear
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    
    
def WriteAlyaKerFuncBCtype3and4_3d(stream, scheme, iload, tf, ux, uy, uz):
    
    stream.write('    TOTAL_NUMBER= 6\n')
    stream.write('    FUNCTIONS=  F_UXX, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  {ux:1.5e} 0.0 0.0\n') # 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UYY, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  0.0 {uy:1.5e} 0.0\n') 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UZZ, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  0.0 0.0 {uz:1.5e}\n') 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UXZ, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  {ux:1.5e} 0.0 {uz:1.5e}\n') 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UYZ, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  0.0 {uy:1.5e} {uz:1.5e}\n') 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')
    stream.write('    FUNCTIONS=  F_UXY, DIMENSIONS= 3\n')
    if scheme == 'Explicit':
        stream.write('      TIME_SHAPE: SMOOTH\n')
    else:
        stream.write('      TIME_SHAPE: LINEAR\n')
    stream.write('      SHAPE_DEFINITION\n')
    stream.write('        2\n')
    stream.write('        0.0  0.0 0.0 0.0\n')
    stream.write(f'        {tf:1.2f}  {ux:1.5e} {uy:1.5e} 0.0\n') 
    stream.write('      END_SHAPE_DEFINITION\n')
    stream.write('    END_FUNCTIONS\n')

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
from RVE_mesher.src.Readers.AlyaMatReader import readAlyaMat

def writeAlyaSet(file, nOfElements):

    stream = open(file, 'w')

    stream.write('ELEMENTS\n')

    for e in range(1,nOfElements+1):
        
        stream.write(f'{e} 1 \n')
        
    stream.write('END_ELEMENTS\n')

    stream.close()


def writeAlyaSetMat(caseName, fileName, generateCohesiveElements):

    stream = open(fileName, 'w')

    stream.write('ELEMENTS\n')

    matlist = readAlyaMat(caseName+'.mat.dat')
    
    for i in range(len(matlist)):
        ielem = matlist[i][0]
        imate = matlist[i][1]
        if imate == 1 or imate == 2:
            stream.write(f'{ielem} {1} \n')
        else:
            stream.write(f'{ielem} {2} \n')
            
    stream.write('END_ELEMENTS\n')

    stream.close()

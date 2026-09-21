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
import numpy

def readBoundaryCondition(file):

    stream = open(file,'r')

    line = stream.readline()

    if line != 'ON_BOUNDARIES\n':
        print('Wrong format for fix.bou')

    bcs_list = []
    ended = False
    while not ended:
        line = stream.readline()

        if line == 'END_ON_BOUNDARIES\n':
            ended = True
        else:
            bcs_list.append(int(line.split()[1]))

    bcs = numpy.array(bcs_list)

    map = numpy.array([0,1,2,3,4,1,2,3,4,5,6], dtype = 'int')

    bcs = map[bcs]

    return bcs

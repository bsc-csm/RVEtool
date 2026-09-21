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

def readAlyaCha(file):

    stream = open(file,'r')

    line = stream.readline()

    cha_list = []
    ended = False
    while not ended:
        line = stream.readline()

        if line == 'END_CHARACTERISTICS\n':
            ended = True
        else:
            cha_list.append(int(line.split()[1]))

    cha_array = numpy.array(cha_list)
    kfl_coh = False
    if max(cha_array) == 7:
        kfl_coh = True
        
    return kfl_coh

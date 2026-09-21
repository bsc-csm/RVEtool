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
def writePeriodicConditions(file, pbcs_i):

    stream = open(file, 'w')

    stream.write('LMAST\n')

    nOfPbcs = pbcs_i.shape[0]
    for i in range(nOfPbcs):
        stream.write(f'{pbcs_i[i,0]+1} {pbcs_i[i,1]+1} \n')

    stream.write('END_LMAST\n')

    stream.close()

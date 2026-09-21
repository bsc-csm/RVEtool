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
def writeElementLocalDirections(file, nOfElements):

    stream = open(file, 'w')

    stream.write('FIELD= 1\n')

    for e in range(1,nOfElements+1):

        stream.write(f'{e} 0.0 0.0 1.0  1.0 0.0 0.0  0.0 1.0 0.0 \n')

    stream.write('END_FIELD')

    stream.close()


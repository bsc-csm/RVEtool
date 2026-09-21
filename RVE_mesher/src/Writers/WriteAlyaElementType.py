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
def writeElementType(file, type_e, nOfLevels):

    stream = open(file, 'w')

    stream.write('CHARACTERISTICS, ELEMENTS\n')

    iHex = 1
    for iLevel in range(nOfLevels):
        for type in type_e:
            stream.write(f'{iHex} {type}\n')
            iHex += 1

    stream.write('END_CHARACTERISTICS\n')

    stream.close()

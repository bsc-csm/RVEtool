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

import sys
import numpy

from opeAlyaRVE import loadAlyaGeoDat

"""
This script generates the field of material system in Alya format from a brick-shaped RVE.
The elemental field of vectors is constant.
"""

def writeAlyaFieDat(source,ne,vecto):
    """
    Write Alya Field file
    """
    # Write Alya set file with only bulk elements
    fo = open(source+".fie.dat","w")
    fo.write("FIELD= 1\n")
    for i in range(len(ne)):
        fo.write(f'{ne[i][0]} ' + vecto +'\n')
    fo.write("END_FIELD\n")
    fo.close()

if __name__ == '__main__':

    # processing command line arguments, get the
    # jobname
    if len(sys.argv)>1:
        print( "Using file:",sys.argv[1])
        source = sys.argv[1]
    else:
        print( "Specify mesh file")
        quit()

    # Load Alya geometry file   
    ne, na = loadAlyaGeoDat(source)

    # Material vectors

    vecto = '0.0 0.0 1.0  1.0 0.0 0.0  0.0 1.0 0.0'
    
    # Write new files
    print('Writting Alya jobName.fie.dat ...')
    writeAlyaFieDat(source,ne,vecto)

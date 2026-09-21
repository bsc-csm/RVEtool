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
from opeAlyaRVE import readAlyaChaDat
"""
This script generates the element set in Alya format from a brick-shaped RVE.
The element set consists of all the elments for the RVE except the interface elements.
"""

def writeAlyaSetDat(source,ne):
    """
    Write Alya Set file
    """
    # Check the existance of interface elements
    try:
        kfl_coh, cha_array = readAlyaChaDat(source+'.cha.dat')
    except:
        kfl_coh = False
        cha_array = numpy.zeros(len(ne))
    # Write Alya set file with only bulk elements
    fo = open(source+".set.dat","w")
    fo.write("ELEMENTS\n")
    for i in range(len(ne)):
        if cha_array[i] == 0:
            fo.write("{0} {1}\n".format(ne[i][0],1))
    fo.write("END_ELEMENTS\n")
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
    
    # Write new files
    print('Writting Alya jobName.set.dat ...')
    writeAlyaSetDat(source,ne)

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
from opeAlyaRVE import getRVEdimensionsAndCentering
from opeAlyaRVE import getRVEnodesBoundaries
from opeAlyaRVE import getRVEelementBoundaries
from opeAlyaRVE import getRVEboundaries

from WriteAlyaBou import writeAlyaBou
from WriteAlyaFix import writeAlyaFix

"""
This script generates the list of external boundaries in Alya format from a brick-shaped RVE.
We assume that it's corners are at (0,0,0) and (lx,ly,lz). The dimensions are determined from the nodal coordinates.
"""

if __name__ == '__main__':

    # processing command line arguments, get the
    # jobname
    if len(sys.argv)>1:
        print( "Using file:",sys.argv[1])
        source = sys.argv[1]
    else:
        print( "Specify mesh file")
        quit()

    # Mapping tolerance
    tol = 1.0e-6
    
    # Load Alya geometry file   
    ne, na = loadAlyaGeoDat(source)
        
    # Get dimensions of the RVE and center to 0,0,0 when necessary
    na, n, x, y, z, lx, ly, lz = getRVEdimensionsAndCentering(na)

    # Get node list from each boundary (RVE face)
    x0, y0, z0, xl, yl, zl = getRVEnodesBoundaries(tol, n, x, y, z, lx, ly, lz)

    # Get element list from each boundary (RVE face)
    e1list, e2list, e3list, e4list, e5list, e6list = getRVEelementBoundaries(ne, x0, xl, y0, yl, z0, zl)
    blist = [[e1list,x0], [e2list,xl], [e3list,y0], [e4list,yl], [e5list,z0], [e6list,zl]]

    # Built RVE element boundaries for each boundary
    b_list, nboun = getRVEboundaries(ne, blist)

    # Write new files
    path = './'
    fileName = source
    print('Writting Alya jobName.bou.dat ...')
    writeAlyaBou(path, fileName, b_list)
    print('Writting Alya jobName.fix.dat ...')
    writeAlyaFix(path, fileName, b_list)

    # Print total bounaries
    print('Total boundaries created:',nboun)
    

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

def writeAlyaFix(path, fileName, blist):
    """
    Write Alya fixity file
    """
    fo = open(path+fileName+".fix.dat","w")
    fo.write("ON_BOUNDARIES\n")
    iboun = 0
    icode = 0
    for i in range(len(blist)):
        b = blist[i]
        icode += 1
        for i in range(len(b)):
            iboun += 1
            fo.write("{0} {1}\n".format(iboun,icode))
    fo.write("END_ON_BOUNDARIES\n")
    fo.close()

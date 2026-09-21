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
from RVE_mesher.src.Readers.GmshReader import readMesh
from RVE_mesher.src.Writers.GmshWriter import writeMesh

import numpy

def detectMaterials(fibres, x_id, T_ei):

    #minMaterialId = T_ei[:,-1].min()
    #maxMaterialId = T_ei[:,-1].max()
    #
    #print(minMaterialId, maxMaterialId)
    #
    # materialMap = numpy.zeros(maxMaterialId+1, dtype='int')

    nOfElements = T_ei.shape[0]

    nOfFibres = fibres.shape[0]

    for e in range(nOfElements):

        material = 0
        
        c_d = (x_id[T_ei[e, :-1], :]).sum(0) / 4.0

        for fibre in range(nOfFibres):
            x = fibres[fibre, 1]
            y = fibres[fibre, 2]
            r = fibres[fibre, -1]

            signedD = (x - c_d[0])**2 + (y - c_d[1])**2 - r*r

            if signedD < 0.0:
                material = fibres[fibre, 4]+1
                break
        
        T_ei[e,-1] = material


    # minMaterialId = T_ei[:, -1].min()
    # maxMaterialId = T_ei[:, -1].max()
    #
    # print(minMaterialId, maxMaterialId)
    #
    # print(materialMap)

    return T_ei

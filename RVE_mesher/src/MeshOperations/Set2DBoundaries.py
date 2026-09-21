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

def set2DBoundaries(b1_f, b2_f, b3_f, b4_f, T_fi):
    nOfFaces = b1_f.shape[0] + b2_f.shape[0] + b3_f.shape[0] + b4_f.shape[0]
    Tb_fi = numpy.zeros((nOfFaces,3), dtype='int')

    offset = 0
    nOfFaces1 = b1_f.shape[0]
    nOfFaces2 = b2_f.shape[0]
    nOfFaces3 = b3_f.shape[0]
    nOfFaces4 = b4_f.shape[0]

    Tb_fi[offset:offset + nOfFaces1, :2] = T_fi[b1_f, :2]
    Tb_fi[offset:offset + nOfFaces1, 2] = 6

    offset += nOfFaces1
    Tb_fi[offset:offset + nOfFaces2, :2] = T_fi[b2_f, :2]
    Tb_fi[offset:offset + nOfFaces2, 2] = 5

    offset += nOfFaces2
    Tb_fi[offset:offset + nOfFaces3, :2] = T_fi[b3_f, :2]
    Tb_fi[offset:offset + nOfFaces3, 2] = 7

    offset += nOfFaces3
    Tb_fi[offset:offset + nOfFaces4, :2] = T_fi[b4_f, :2]
    Tb_fi[offset:offset + nOfFaces4, 2] = 4

    return Tb_fi

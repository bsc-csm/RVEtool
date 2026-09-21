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
def gmsh3DWriter(file, x_id, T_ei, T_fi):
    
    stream = open(file, 'w')

    writeHeader(stream)

    writePhysicalNames(stream)

    writeNodes(stream, x_id)

    writeElements(stream, T_ei, T_fi)

    stream.close()

def writePhysicalNames(stream):

    stream.write('$PhysicalNames\n')
    stream.write('10\n')
    stream.write('3 1 "bulk"\n')
    stream.write('3 2 "fibre1"\n')
    stream.write('3 3 "fibre2"\n')
    stream.write('3 4 "cohesive"\n')
    stream.write('2 5 "faces_x0"\n')
    stream.write('2 6 "faces_x1"\n')
    stream.write('2 7 "faces_y0"\n')
    stream.write('2 8 "faces_y1"\n')
    stream.write('2 9 "faces_z0"\n')
    stream.write('2 10 "faces_z1"\n')
    stream.write('$EndPhysicalNames\n')

def writeHeader(stream):

    stream.write('$MeshFormat\n')
    stream.write('2.2 0 8\n')
    stream.write('$EndMeshFormat\n')

def writeNodes(stream, x_id):

    stream.write('$Nodes\n')

    nOfNodes = x_id.shape[0]
    stream.write(f'{nOfNodes}\n')
    for i in range(nOfNodes):
        stream.write(f'{i+1} {x_id[i,0]} {x_id[i,1]} {x_id[i,2]}\n')

    stream.write('$EndNodes\n')

def writeElements(stream, T_ei, T_fi):

    stream.write('$Elements\n')

    nOfHexes = T_ei.shape[0]
    nOfQuads = T_fi.shape[0]
    stream.write(f'{nOfHexes + nOfQuads}\n')


    for f in range(nOfHexes):
        stream.write(f'{f+1} 5 2 {T_ei[f, -1]+1} {T_ei[f, -1]+1} {T_ei[f, 0] + 1} {T_ei[f, 1] + 1} {T_ei[f, 2] + 1} {T_ei[f, 3] + 1} {T_ei[f, 4] + 1} {T_ei[f, 5] + 1} {T_ei[f, 6] + 1} {T_ei[f, 7] + 1} \n')

    for f in range(nOfQuads):
        stream.write(f'{nOfHexes+f+1} 3 2 {T_fi[f,-1]+1} {T_fi[f,-1]+1} {T_fi[f,0]+1} {T_fi[f,1]+1} {T_fi[f,2]+1} {T_fi[f,3]+1} \n')

    stream.write('$EndElements')

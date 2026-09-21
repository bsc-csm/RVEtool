#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
# Licensed under the GNU Lesser General Public License, version 3
# or (at your option) any later version.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this program. If not, see
# <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: LGPL-3.0-or-later
#
def writeAlyaDom(file, filename, ndime, nmate, generateCohesiveElements, params_solver):
    """ Alya caseName.dom.dat file
    """

    # Get inputs
    try:
        BCtype = str(params_solver['BCtype'])
    except:
        BCtype = 'Periodic'
    try:
        multiStep = bool(params_solver['multiStep'])
    except:
        multiStep = False
        
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('DIMENSIONS\n')
    #stream.write('  NODAL_POINTS      = %d\n' % npoin)
    #stream.write('  ELEMENTS          = %d\n' % nelem)
    #stream.write('  BOUNDARIES        = %d\n' % nboun)
    if multiStep:
        stream.write('  INCLUDE ./msh/%s.dims.dat\n' % filename)
    else:
        stream.write('  INCLUDE ../msh/%s.dims.dat\n' % filename)
    stream.write('  SPACE_DIMENSIONS  = %d\n' % ndime)
    if ndime == 2:
        stream.write('  TYPES_OF_ELEMENTS = QUA04\n')
    elif ndime == 3:
        stream.write('  TYPES_OF_ELEMENTS = HEX08\n')
    nmate_aux = nmate
    if generateCohesiveElements:
        nmate_aux = nmate - 1
    stream.write('  MATERIALS         = %d\n' % nmate_aux)
    stream.write('  FIELDS            = 1\n')
    stream.write('    FIELD= 1, DIMENSIONS= %d, ELEMENTS\n' % (ndime*ndime))
    stream.write('  END_FIELDS\n')
    stream.write('END_DIMENSIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('STRATEGY\n')
    stream.write('  INTEGRATION_RULE:                OPEN\n')
    stream.write('  DOMAIN_INTEGRATION_POINTS=       0\n')
    if ndime == 2:
        stream.write('  SCALE:                           XSCAL= 1.0 YSCAL= 1.0\n')
        stream.write('  TRANSLATION:                     XTRAN= 0.0 YTRAN= 0.0\n')
    else:
        stream.write('  SCALE:                           XSCAL= 1.0 YSCAL= 1.0 ZSCAL= 1.0\n')
        stream.write('  TRANSLATION:                     XTRAN= 0.0 YTRAN= 0.0 ZTRAN= 0.0\n')
    stream.write('  EXTRAPOLATE_BOUNDARY_CONDITIONS: ON\n')
    stream.write('  BOUNDARY_ELEMENT:                OFF\n')
    stream.write('  GROUPS=                          1024, PARALLEL_FRONTAL\n')
    stream.write('END_STRATEGY\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('GEOMETRY\n')
    if multiStep:
        stream.write('  INCLUDE ./msh/%s.geo.dat\n' % filename)
        stream.write('  INCLUDE ./msh/%s.mat.dat\n' % filename)
        if generateCohesiveElements:
            stream.write('  INCLUDE ./msh/%s.cha.dat\n' % filename)
        if BCtype == 'Periodic':
            stream.write('  INCLUDE ./msh/%s.per.dat\n' % filename)
    else:
        stream.write('  INCLUDE ../msh/%s.geo.dat\n' % filename)
        stream.write('  INCLUDE ../msh/%s.mat.dat\n' % filename)
        if generateCohesiveElements:
            stream.write('  INCLUDE ../msh/%s.cha.dat\n' % filename)
        if BCtype == 'Periodic':
            stream.write('  INCLUDE ../msh/%s.per.dat\n' % filename)
    stream.write('END_GEOMETRY\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('SETS\n')
    if multiStep:
        stream.write('  INCLUDE ./msh/%s.set.dat\n' % filename)
    else:
        stream.write('  INCLUDE ../msh/%s.set.dat\n' % filename)
    stream.write('END_SETS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS\n')
    if multiStep:
        stream.write('  INCLUDE ./msh/%s.fix.bou\n' % filename)
    else:
        stream.write('  INCLUDE ../msh/%s.fix.bou\n' % filename)
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('FIELDS\n')
    if multiStep:
        stream.write('  INCLUDE ./msh/%s.fie.dat\n' % filename)
    else:
        stream.write('  INCLUDE ../msh/%s.fie.dat\n' % filename)
    stream.write('END_FIELDS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()

    

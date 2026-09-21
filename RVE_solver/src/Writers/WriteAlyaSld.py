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
from RVE_solver.src.Writers.WriteAlyaBCtype1 import WriteAlyaBCtype1_2d, WriteAlyaBCtype1_3d
from RVE_solver.src.Writers.WriteAlyaBCtype2 import WriteAlyaBCtype2_2d, WriteAlyaBCtype2_3d
from RVE_solver.src.Writers.WriteAlyaBCtype3 import WriteAlyaBCtype3_3d
from RVE_solver.src.Writers.WriteAlyaBCtype4 import WriteAlyaBCtype4_3d

def writeAlyaSld2D(file, filename, dash_iload, kfl_coh, nmate, iload, lx, ly, lz, le, debug,
                   params_solver, params_material, params_job):
    """ Alya caseName.sld.dat file
    """

    try:
        project_name = str(params_job['Project'])
    except:
        project_name = 'Name'
    try:
        scheme = str(params_solver['TimeIntegration']['scheme'])
    except:
        scheme = 'Implicit'
    try:
        analysis = str(params_solver['TimeIntegration']['analysis'])
    except:
        analysis = 'Static'
    try:
        mscaling = float(params_solver['TimeIntegration']['mscaling'])
    except:
        mscaling = 1.0
    try:
        vecto = str(params_solver['vecto'])
    except:
        vecto = False
    try:
        matModel = str(params_solver['matModel'])
    except:
        matModel = 'Elastic'
    
    # Get general material properties (mandatory)
    rhof  = float(params_material['Fibre']['rhof'])
    E22   = float(params_material['Fibre']['E22'])
    nu12  = float(params_material['Fibre']['nu12'])
    rhom  = float(params_material['Matrix']['rhom'])
    if matModel == 'Harli':
        E     = float(params_material['Matrix']['Elastic']['E'])
        nu    = float(params_material['Matrix']['Elastic']['nu'])
        sigY0 = float(params_material['Matrix']['Plasticity Harli']['sigY0'])
        H     = float(params_material['Matrix']['Plasticity Harli']['H'])
        beta  = float(params_material['Matrix']['Plasticity Harli']['beta'])
    elif matModel == 'Melro':
        E     = float(params_material['Matrix']['Elastic']['E'])
        nu    = float(params_material['Matrix']['Elastic']['nu'])
        nup = float(params_material['Matrix']['Plasticity Melro']['nup'])
        YT = float(params_material['Matrix']['Damage Melro']['YT'])
        YC = float(params_material['Matrix']['Damage Melro']['YC'])
        Gc = float(params_material['Matrix']['Damage Melro']['Gc'])
        try:
            alpha = float(params_material['Matrix']['Thermal']['alpha'])
        except:
            alpha = 5.2e-05
        try:
            eta_visco = float(params_material['Matrix']['Damage Melro']['eta_visco'])
        except:
            eta_visco = 0
        try:
            dmax = float(params_material['Matrix']['Damage Melro']['dmax'])
        except:
            dmax = 0.9999
    else:
        try:
            E     = float(params_material['Matrix']['E'])
            nu    = float(params_material['Matrix']['nu'])
        except:
            E     = float(params_material['Matrix']['Elastic']['E'])
            nu    = float(params_material['Matrix']['Elastic']['nu'])
            
    # Cohesives (optional)
    try:
        rhoc  = float(params_material['Cohesive']['rhoc'])
        GIc   = float(params_material['Cohesive']['GIc'])
        GIIc  = float(params_material['Cohesive']['GIIc'])
        tauI  = float(params_material['Cohesive']['tauI'])
        tauII = float(params_material['Cohesive']['tauII'])
        etaBK = float(params_material['Cohesive']['etaBK'])
        Kp    = float(params_material['Cohesive']['Kp'])
        etaCoh = float(params_material['Cohesive']['etaCoh'])
        dmaxCoh = float(params_material['Cohesive']['dmaxCoh'])
    except:
        rhoc, GIc, GIIc, tauI, tauII, etaBK, Kp, etaCoh, dmaxCoh = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0

    # Get parameters solver
    try:
        scheme = str(params_solver['TimeIntegration']['scheme'])
    except:
        scheme = 'Implicit'
    try:
        analysis = str(params_solver['TimeIntegration']['analysis'])
    except:
        analysis = 'Static'
    try:
        mscaling = float(params_solver['TimeIntegration']['mscaling'])
    except:
        mscaling = 1.0
    try:
        vecto = bool(params_solver['vecto'])
    except:
        vecto = False
    try:
        BCtype = str(params_solver['BCtype'])
    except:
        BCtype = 'Periodic'
    try:
        nlgeom = bool(params_solver['nlgeom'])
    except:
         nlgeom = True
    try:
        moderateDissipation = bool(params_solver['TimeIntegration']['moderateDissipation'])
    except:
        moderateDissipation = False
    try:
        kfl_dama = bool(params_solver['kfl_dama'])
    except:
        kfl_dama = False
    try:
        tolOuterDispl = float(params_solver['TimeIntegration']['tolOuterDispl'])
    except:
        tolOuterDispl = 1.0e-2
    try:
        tolOuterForce = float(params_solver['TimeIntegration']['tolOuterForce'])
    except:
        tolOuterForce = 5.0e-3
    try:
        nMaxOuter = int(params_solver['TimeIntegration']['nMaxOuter'])
    except:
        nMaxOuter = 20
        
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('$\n')
    stream.write(f'$ {filename+dash_iload:s}\n')
    stream.write('$\n')
    stream.write('$ Dimensions:\n')
    stream.write(f'$   lx= {lx:1.5f}\n')
    stream.write(f'$   ly= {ly:1.5f}\n')
    stream.write(f'$   lz= {lz:1.5f} (out-of-plane)\n')
    stream.write('$\n')
    stream.write('$ Boundary conditions:\n')
    stream.write('$\n')
    stream.write('$   D            C               4\n')         
    stream.write('$    o----------o          o----------o\n')        
    stream.write('$    |          |          |          |\n')      
    stream.write('$    |          |          |          |\n')   
    stream.write('$    |          |        1 |          | 2\n')
    stream.write('$    |          |          |          |\n')
    stream.write('$    |          |          |          |\n')
    stream.write('$    o----------o          o----------o\n')
    stream.write('$   A            B               3  \n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$   ^ y\n')
    stream.write('$   |\n')
    stream.write('$   |      x\n')
    stream.write('$   o----->\n')
    stream.write('$\n')
    stream.write('$   CODE 1: LEFT,  X= 0\n')
    stream.write('$   CODE 2: RIGHT, X= lx\n')
    stream.write('$   CODE 3: BOT,   Y= 0\n')
    stream.write('$   CODE 4: TOP,   Y= ly\n')
    stream.write('$\n')
    stream.write('$      Edges         Vertices\n')
    stream.write('$   ------------------------------------------------\n')
    stream.write('$   Slave Master    Slave Master\n')
    stream.write('$    DC    AB         B     A\n')
    stream.write('$    BC    AD         C     A\n')
    stream.write('$                     D     A\n')  
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$ Materials:\n')
    stream.write('$    CODE 1: MATRIX\n')
    stream.write('$    CODE 2: FIBER\n')
    stream.write('$    CODE 3: DAMAGED FIBER (OPTIONAL)\n')
    stream.write('$     ...\n')
    stream.write('$    CODE N: COHESIVE (OPTIONAL)\n')
    stream.write('$\n')
    stream.write(f'$   le= {le:1.5f}\n')
    stream.write('$\n')
    stream.write('$ Units:     SI (-)\n')
    stream.write('$\n')
    stream.write(f'$ Reference: {project_name:s} project\n')
    stream.write('$\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('  PROBLEM_DEFINITION\n')
    if analysis == 'Static':
        stream.write('    TEMPORAL_DERIVATIVES: STATIC\n')
    else:
        stream.write('    TEMPORAL_DERIVATIVES: DYNAMIC\n')
    if nlgeom:
        stream.write('    NLGEOM:               ON\n')
    else:
        stream.write('    NLGEOM:               OFF\n')
    stream.write('    THERMAL_ANALYSIS:     OFF\n')
    stream.write('    PLANE:                STRAIN\n')
    stream.write(f'    THICKNESS_OUT_OF_PLANE= {lz}\n')
    stream.write('  END_PROBLEM_DEFINITION\n')
    stream.write('  PROPERTIES\n')
    stream.write('    MATERIAL          = 1\n')
    stream.write(f'    DENSITY           = {rhom:1.4e}\n' )
    if matModel == 'Elastic':
        stream.write('    CONSTITUTIVE_MODEL: ISOTROPIC \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f}\n')
    elif matModel == 'Harli':
        stream.write('    CONSTITUTIVE_MODEL: HARLI \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f} {sigY0:1.4e} {H:1.4f} {beta:1.4f}\n')
    elif matModel == 'Melro':
        stream.write('    CONSTITUTIVE_MODEL: MELRO, CLASSICAL \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f} {alpha:1.4e} {nup:1.4f} {YT:1.4f} {YC:1.4f} {Gc:1.4f} {eta_visco:1.1e} {dmax:1.4f} {1} {1.0e-3:1.1e} {100}\n')
    stream.write('    MATERIAL          = 2\n')
    stream.write(f'    DENSITY           = {rhof:1.4e}\n' )
    stream.write('    CONSTITUTIVE_MODEL: ISOTROPIC \\ \n')
    stream.write(f'      {E22:1.4e} {nu12:1.4f}\n')
    if kfl_coh == True:
        stream.write(f'    MATERIAL          = {nmate}\n')
        stream.write(f'    DENSITY           = {rhoc:1.4e} {Kp:1.1e}\n')
        if scheme == 'Explicit':
            stream.write('    COHESIVE_MODEL: TURON, ORIGINAL \\ \n')
        else:
            stream.write('    COHESIVE_MODEL: TURON, ORIGINAL, ANALYTICAL \\ \n')
        stream.write(f'      {GIc:1.5f} {GIIc:1.5f} {tauI:1.5f} {Kp:1.2e} {etaBK:1.3f} {etaCoh:1.3e} {0.0:1.4f} {dmaxCoh:1.6f} {0.0:1.1f} {1.0:1.1f}\n')
    stream.write('  END_PROPERTIES\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    if scheme == 'Implicit':
        stream.write('  TIME_TREATMENT:       IMPLICIT\n')
        if analysis == 'Dynamic':
            if moderateDissipation == True:
                stream.write('  TIME_INTEGRATION:     NEWMARK, NEWALPHA= 0.0, NEWBETA = 0.444, NEWGAMMA= 0.833\n')
            else:
                stream.write('  TIME_INTEGRATION:     NEWMARK, DAMPED\n')
        else:
            stream.write('  TIME_INTEGRATION:     NEWMARK\n')
        stream.write('  STEADY_STATE:         OFF\n')
        stream.write('  ALGEBRAIC_SOLVER\n')
        if kfl_coh == True or matModel == 'Melro' or matModel == 'Nguyen':
            stream.write('    SOLVER:             GMRES, KRYLOV= 200\n')
        else:
            stream.write('    SOLVER:             CG\n')
        stream.write('    CONVERGENCE:        ITERATIONS= 5000, TOLERANCE= 1.0E-6, ADAPTATIVE, RATIO= 1.0E-3\n')
        if BCtype == 'Linear' or BCtype == 'Standard' or BCtype == 'Dirichlet':
            stream.write('    PRECONDITIONER:     RAS, BLOCK\n')
        else:
            if kfl_coh == True or matModel == 'Melro' or matModel == 'Nguyen':
                stream.write('    PRECONDITIONER:     BLOCK_DIAGONAL\n')
                stream.write('    COARSE:             ON\n')
            else:
                stream.write('    PRECONDITIONER:     DIAGONAL\n')
                stream.write('    COARSE:             OFF\n')
        stream.write('    OPTIONS:            ZERO_FIXITY\n')
        stream.write('    RESIDUAL:           RHS\n')
        if debug:
            stream.write('    OUTPUT:             CONVERGENCE\n')
        stream.write('  END_ALGEBRAIC_SOLVER\n')
        if kfl_dama == True:
            stream.write('  TIME_STEP_STRAGEGY:  ADAPTATIVE\n')
            stream.write('  DT_MIN= 1.0e-8\n')
            stream.write('  DT_MAX= 0.5\n')
            stream.write('  N_INN_TARGET= 15\n')
            stream.write('  ALPHA_INCREASE= 1.5\n')
        stream.write('  RESIDUAL:            STANDARD\n') 
        stream.write('  SAFETY_FACTOR=       1.0\n') 
        stream.write(f'  CONVERGENCE_TOLER=   {tolOuterDispl:1.4e}, {tolOuterForce:1.4e}\n')
        stream.write(f'  MAXIMUM_ITERATION=   {nMaxOuter}\n')
        stream.write('  ELMAT:               SYMMETRIC\n')
    else:
        stream.write('  TIME_TREATMENT:      EXPLICIT\n')
        stream.write('  TIME_INTEGRATION:    TCHAMWA_WIELGOSZ, PHITW= 1.033\n')
        stream.write('  STEADY_STATE:        OFF\n')
        stream.write(f'  MASS_SCALING=        {mscaling:1.4e}\n')      
        stream.write('  SAFETY_FACTOR=       0.9\n')
        stream.write('  ELEMENT_LENGTH:      VOLUME\n')
        stream.write('  TIME_STEP_STRAGEGY:  MIN_LENGTH, UPDATED\n')
    if vecto == True:
        stream.write('  VECTORIZED_ASSEMBLY: ON\n')
    else:
        stream.write('  VECTORIZED_ASSEMBLY: OFF\n')
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    stream.write('  START_POSTPROCESS_AT: STEP= 0\n')
    if debug:
        stream.write('  POSTPROCESS PARTI\n')
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS FIXNO\n')
        stream.write('  POSTPROCESS BOCOD\n')
        stream.write('  POSTPROCESS PERIO\n')
        stream.write('  POSTPROCESS NPOIN\n')
        stream.write('  POSTPROCESS NELEM\n')
        stream.write('  POSTPROCESS BOSET\n')
        stream.write('  POSTPROCESS ELSET\n')
        stream.write('$  POSTPROCESS NOSET\n')
        stream.write('  POSTPROCESS ELNOR\n')
        stream.write('  POSTPROCESS STACK\n')
        stream.write('  POSTPROCESS PELCH\n')
        stream.write('  POSTPROCESS PELTY\n')
        stream.write('  POSTPROCESS SRPRO\n')
        stream.write('  POSTPROCESS BVESS\n')
        stream.write('  POSTPROCESS DISPL\n')
    else:
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS DISPL\n')
    if matModel == 'Melro':
        stream.write('  POSTPROCESS EQPLA\n')
        stream.write('  POSTPROCESS DAMAP\n')
    elif matModel == 'Harli':
        stream.write('  POSTPROCESS EQPLA\n')
    elif matModel == 'Nguyen':
        stream.write('  POSTPROCESS EQPLA\n')
    if kfl_coh == True:
        stream.write('  POSTPROCESS DCOHE\n')
    stream.write('  ELEMENT_SET\n')
    stream.write('    EPSXX\n')
    stream.write('    EPSYY\n')
    stream.write('    EPSXY\n')
    stream.write('    SIGXX\n')
    stream.write('    SIGYY\n')
    stream.write('    SIGXY\n')
    stream.write('$    DGR11\n')
    stream.write('$    DGR12\n')
    stream.write('$    DGR21\n')
    stream.write('$    DGR22\n')
    if matModel == 'Melro':
        stream.write('    EQPLA\n')
        stream.write('    DAMAP\n')
    if kfl_coh == True:
        stream.write('    DCOHE\n')
    stream.write('  END_ELEMENT_SET\n')
    stream.write('  MICROMECHANICS: ON\n')
    stream.write('     DROP_PERCENTAGE= 10\n')
    if iload == '22' or iload == 'XX' or iload == '22c' or iload == 'XXc':
        icom = 1
    if iload == '33' or iload == 'YY' or iload == '33c' or iload == 'YYc':
        icom = 2
    if iload == '12' or iload == '12s' or iload == '12p' or iload == 'XZ':
        icom = 3
    stream.write(f'     STRESS={icom}\n')
    stream.write('  END_MICROMECHANICS\n')
    stream.write('  MESSAGE_LIVE: OFF\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS, TRANSIENT\n')
    if BCtype == 'Periodic':

        WriteAlyaBCtype1_2d(stream)
        
    elif BCtype == 'Linear':

        WriteAlyaBCtype2_2d(stream,iload)
        
    elif BCtype == 'Standard' or BCtype == 'Manual':
        stream.write('  CODES, NODES\n')
        if iload == '11' or iload == 'XX' or iload == '11c' or iload == 'XXc':
            # Transverse tension/compression
            stream.write('            1 11 0.0 0.0\n')
            stream.write('        1 & 3 11 0.0 0.0\n')
            stream.write('        1 & 4 11 0.0 0.0\n')
            stream.write('            2 11 1.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
            stream.write('        2 & 3 11 1.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
            stream.write('        2 & 4 11 1.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
            stream.write('            3 01 0.0 0.0\n')
            stream.write('            4 01 0.0 0.0\n')
        elif iload == '22' or iload == 'YY' or iload == '22c' or iload == 'YYc':
            # Transverse tension/compression
            stream.write('            1 10 0.0 0.0\n')
            stream.write('        1 & 3 11 0.0 0.0\n')
            stream.write('        1 & 4 11 0.0 1.0, DISCRETE_FUNCTIONS= F_UYY\n')
            stream.write('            2 10 0.0 0.0\n')
            stream.write('        2 & 3 11 0.0 0.0\n')
            stream.write('        2 & 4 11 0.0 1.0, DISCRETE_FUNCTIONS= F_UYY\n')
            stream.write('            3 11 0.0 0.0\n')
            stream.write('            4 11 0.0 1.0, DISCRETE_FUNCTIONS= F_UYY\n')
        elif iload == '12' or iload == 'XY':
            # In-plane shear
            stream.write('            1 01 0.0 0.0\n')
            stream.write('        1 & 3 11 0.0 0.0\n')
            stream.write('        1 & 4 11 1.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
            stream.write('            2 01 0.0 1.0, DISCRETE_FUNCTIONS= F_UYY\n')
            stream.write('        2 & 3 11 0.0 1.0, DISCRETE_FUNCTIONS= F_UYY\n')
            stream.write('        2 & 4 11 1.0 1.0, DISCRETE_FUNCTIONS= F_UXY\n')
            stream.write('            3 10 0.0 0.0\n')
            stream.write('            4 10 1.0 0.0, DISCRETE_FUNCTIONS= F_UXX\n')
    
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()

    
def writeAlyaSld3D(file, filename, dash_iload, kfl_coh, nmate, iload, lx, ly, lz, le, debug,
                   params_solver, params_material, params_job):
    """ Alya caseName.sld.dat file
    """
    
    try:
        project_name = str(params_job['Project'])
    except:
        project_name = 'Name'
    try:
        matModel = str(params_solver['matModel'])
    except:
        matModel = 'Elastic'
        
    # Get general material properties (mandatory)    
    rhof  = float(params_material['Fibre']['rhof'])
    E11   = float(params_material['Fibre']['E11'])
    E22   = float(params_material['Fibre']['E22'])
    nu12  = float(params_material['Fibre']['nu12'])
    nu23  = float(params_material['Fibre']['nu23'])
    G12   = float(params_material['Fibre']['G12'])

    rhom  = float(params_material['Matrix']['rhom'])
    if matModel == 'Harli':
        E     = float(params_material['Matrix']['Elastic']['E'])
        nu    = float(params_material['Matrix']['Elastic']['nu'])
        sigY0 = float(params_material['Matrix']['Plasticity Harli']['sigY0'])
        H     = float(params_material['Matrix']['Plasticity Harli']['H'])
        beta  = float(params_material['Matrix']['Plasticity Harli']['beta'])
    elif matModel == 'Melro':
        E     = float(params_material['Matrix']['Elastic']['E'])
        nu    = float(params_material['Matrix']['Elastic']['nu'])
        nup = float(params_material['Matrix']['Plasticity Melro']['nup'])
        YT = float(params_material['Matrix']['Damage Melro']['YT'])
        YC = float(params_material['Matrix']['Damage Melro']['YC'])
        Gc = float(params_material['Matrix']['Damage Melro']['Gc'])
        try:
            alpha = float(params_material['Matrix']['Thermal']['alpha'])
        except:
            alpha = 5.2e-05
        try:
            eta_visco = float(params_material['Matrix']['Damage Melro']['eta_visco'])
        except:
            eta_visco = 0
        try:
            dmax = float(params_material['Matrix']['Damage Melro']['dmax'])
        except:
            dmax = 0.9999
    elif matModel == 'Nguyen':
        order = int(params_material['Matrix']['Plasticity Nguyen']['order'])
        K = float(params_material['Matrix']['Plasticity Nguyen']['K'])
        G = float(params_material['Matrix']['Plasticity Nguyen']['G'])
        alpha = float(params_material['Matrix']['Plasticity Nguyen']['alpha'])
        vp = float(params_material['Matrix']['Plasticity Nguyen']['vp'])
        eta = float(params_material['Matrix']['Plasticity Nguyen']['eta'])
        p = float(params_material['Matrix']['Plasticity Nguyen']['p'])
        sigc0 = float(params_material['Matrix']['Plasticity Nguyen']['sigc0'])
        c0 = float(params_material['Matrix']['Plasticity Nguyen']['c0'])
        Hc0 = float(params_material['Matrix']['Plasticity Nguyen']['Hc0'])
        hc = float(params_material['Matrix']['Plasticity Nguyen']['hc'])
        sigt0 = float(params_material['Matrix']['Plasticity Nguyen']['sigt0'])
        t0 = float(params_material['Matrix']['Plasticity Nguyen']['t0'])
        Ht0 = float(params_material['Matrix']['Plasticity Nguyen']['Ht0'])
        ht = float(params_material['Matrix']['Plasticity Nguyen']['ht'])
        hb0 = float(params_material['Matrix']['Plasticity Nguyen']['hb0'])
        hb1 = float(params_material['Matrix']['Plasticity Nguyen']['hb1'])
        hb2 = float(params_material['Matrix']['Plasticity Nguyen']['hb2'])
        hb3 = float(params_material['Matrix']['Plasticity Nguyen']['hb3'])
        K1 = float(params_material['Matrix']['Plasticity Nguyen']['K1'])
        K2 = float(params_material['Matrix']['Plasticity Nguyen']['K2'])
        K3 = float(params_material['Matrix']['Plasticity Nguyen']['K3'])
        K4 = float(params_material['Matrix']['Plasticity Nguyen']['K4'])
        K5 = float(params_material['Matrix']['Plasticity Nguyen']['K5'])
        K6 = float(params_material['Matrix']['Plasticity Nguyen']['K6'])
        K7 = float(params_material['Matrix']['Plasticity Nguyen']['K7'])
        K8 = float(params_material['Matrix']['Plasticity Nguyen']['K8'])
        k1 = float(params_material['Matrix']['Plasticity Nguyen']['k1'])
        k2 = float(params_material['Matrix']['Plasticity Nguyen']['k2'])
        k3 = float(params_material['Matrix']['Plasticity Nguyen']['k3'])
        k4 = float(params_material['Matrix']['Plasticity Nguyen']['k4'])
        k5 = float(params_material['Matrix']['Plasticity Nguyen']['k5'])
        k6 = float(params_material['Matrix']['Plasticity Nguyen']['k6'])
        k7 = float(params_material['Matrix']['Plasticity Nguyen']['k7'])
        k8 = float(params_material['Matrix']['Plasticity Nguyen']['k8'])
        G1 = float(params_material['Matrix']['Plasticity Nguyen']['G1'])
        G2 = float(params_material['Matrix']['Plasticity Nguyen']['G2'])
        G3 = float(params_material['Matrix']['Plasticity Nguyen']['G3'])
        G4 = float(params_material['Matrix']['Plasticity Nguyen']['G4'])
        G5 = float(params_material['Matrix']['Plasticity Nguyen']['G5'])
        G6 = float(params_material['Matrix']['Plasticity Nguyen']['G6'])
        G7 = float(params_material['Matrix']['Plasticity Nguyen']['G7'])
        G8 = float(params_material['Matrix']['Plasticity Nguyen']['G8'])
        g1 = float(params_material['Matrix']['Plasticity Nguyen']['g1'])
        g2 = float(params_material['Matrix']['Plasticity Nguyen']['g2'])
        g3 = float(params_material['Matrix']['Plasticity Nguyen']['g3'])
        g4 = float(params_material['Matrix']['Plasticity Nguyen']['g4'])
        g5 = float(params_material['Matrix']['Plasticity Nguyen']['g5'])
        g6 = float(params_material['Matrix']['Plasticity Nguyen']['g6'])
        g7 = float(params_material['Matrix']['Plasticity Nguyen']['g7'])
        g8 = float(params_material['Matrix']['Plasticity Nguyen']['g8'])
    else:
        try:
            E     = float(params_material['Matrix']['E'])
            nu    = float(params_material['Matrix']['nu'])
        except:
            E     = float(params_material['Matrix']['Elastic']['E'])
            nu    = float(params_material['Matrix']['Elastic']['nu'])
            
    # Cohesives (optional)
    try:
        rhoc  = float(params_material['Cohesive']['rhoc'])
        GIc   = float(params_material['Cohesive']['GIc'])
        GIIc  = float(params_material['Cohesive']['GIIc'])
        tauI  = float(params_material['Cohesive']['tauI'])
        tauII = float(params_material['Cohesive']['tauII'])
        etaBK = float(params_material['Cohesive']['etaBK'])
        Kp    = float(params_material['Cohesive']['Kp'])
        etaCoh = float(params_material['Cohesive']['etaCoh'])
        dmaxCoh = float(params_material['Cohesive']['dmaxCoh'])
    except:
        rhoc, GIc, GIIc, tauI, tauII, etaBK, Kp, etaCoh, dmaxCoh = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
        
    # Get parameters solver
    try:
        scheme = str(params_solver['TimeIntegration']['scheme'])
    except:
        scheme = 'Implicit'
    try:
        analysis = str(params_solver['TimeIntegration']['analysis'])
    except:
        analysis = 'Static'
    try:
        mscaling = float(params_solver['TimeIntegration']['mscaling'])
    except:
        mscaling = 1.0
    try:
        vecto = bool(params_solver['vecto'])
    except:
        vecto = False
    try:
        BCtype = str(params_solver['BCtype'])
    except:
        BCtype = 'Periodic'
    try:
        nlgeom = bool(params_solver['nlgeom'])
    except:
         nlgeom = True
    try:
        moderateDissipation = bool(params_solver['TimeIntegration']['moderateDissipation'])
    except:
        moderateDissipation = False
    try:
        kfl_dama = bool(params_solver['kfl_dama'])
    except:
        kfl_dama = False
    try:
        tolOuterDispl = float(params_solver['TimeIntegration']['tolOuterDispl'])
    except:
        tolOuterDispl = 1.0e-2
    try:
        tolOuterForce = float(params_solver['TimeIntegration']['tolOuterForce'])
    except:
        tolOuterForce = 5.0e-3
    try:
        nMaxOuter = int(params_solver['TimeIntegration']['nMaxOuter'])
    except:
        nMaxOuter = 20
        
         
    # Preliminary calculations
    G23  = E22/2.0/(1+nu23)
    
    stream = open(file, 'w')

    stream.write('$-------------------------------------------------------------------\n')
    stream.write('$\n')
    stream.write(f'$ {filename+dash_iload:s}\n')
    stream.write('$\n')
    stream.write('$ Dimensions:\n')
    stream.write(f'$   lx= {lx:1.5f}\n')
    stream.write(f'$   ly= {ly:1.5f}\n')
    stream.write(f'$   lz= {lz:1.5f}\n')     
    stream.write('$\n')
    stream.write('$ Boundary conditions:\n')
    stream.write('$\n')
    stream.write('$   D            C\n') 
    stream.write('$    o----------o          o----------o\n')        
    stream.write('$    |\         |\         |\         |\ \n')      
    stream.write('$    | \        | \        | \    4   | \ \n')   
    stream.write('$    |  \ H     |  \ G     |  \  5    |  \ \n')
    stream.write('$    |   o------+---o      |   o------+---o\n')
    stream.write('$    |   |      |   |      | 1 |      | 2 |\n')
    stream.write('$    o---+------o   |      o---+------o   |\n')
    stream.write('$   A \  |     B \  |       \  |    6  \  |\n')
    stream.write('$      \ |        \ |        \ |   3    \ |\n')
    stream.write('$       \|         \|         \|         \|\n')
    stream.write('$        o----------o          o----------o\n')
    stream.write('$       E            F\n')
    stream.write('$   ^ y\n')
    stream.write('$   |\n')
    stream.write('$   |      x\n')
    stream.write('$   o----->\n')
    stream.write('$    \ \n')
    stream.write('$    _\/ z\n')
    stream.write('$\n')
    stream.write('$   CODE 1: LEFT,  X= 0\n')
    stream.write('$   CODE 2: RIGHT, X= lx\n')
    stream.write('$   CODE 3: BOT,   Y= 0\n')
    stream.write('$   CODE 4: TOP,   Y= ly\n')
    stream.write('$   CODE 5: BACK,  Z= 0\n')
    stream.write('$   CODE 6: FRONT, Z= lz\n')
    stream.write('$\n')
    stream.write('$      Faces           Edges         Vertices\n')
    stream.write('$   ------------------------------------------------\n')
    stream.write('$   Slave Master    Slave Master    Slave Master\n')
    stream.write('$    BCGF  ADHE      EF    AB         B     A\n')
    stream.write('$                    DC    AB         D     A\n')
    stream.write('$                    HG    AB         E     A\n')  
    stream.write('$    DHGC  AEFB      BF    AE         C     A\n')
    stream.write('$                    DH    AE         H     A\n')
    stream.write('$                    CG    AE         F     A\n')
    stream.write('$    EFGH  ABCD      BC    AD         G     A\n')
    stream.write('$                    EH    AD\n')        
    stream.write('$                    FG    AD\n')
    stream.write('$\n')
    stream.write('$\n')
    stream.write('$ Materials:\n')
    stream.write('$    CODE 1: MATRIX\n')
    stream.write('$    CODE 2: FIBER\n')
    stream.write('$    CODE 3: DAMAGED FIBER (OPTIONAL)\n')
    stream.write('$     ...\n')
    stream.write('$    CODE N: COHESIVE (OPTIONAL)\n')
    stream.write('$\n')
    stream.write('$ Mesh details:\n')
    stream.write(f'$   le= {le:1.5f}\n')
    stream.write('$\n')
    stream.write('$ Units:     SI (-)\n')
    stream.write('$\n')
    stream.write(f'$ Reference: {project_name:s} project\n')
    stream.write('$\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('PHYSICAL_PROBLEM\n')
    stream.write('  PROBLEM_DEFINITION\n')
    if analysis == 'Static':
        stream.write('    TEMPORAL_DERIVATIVES: STATIC\n')
    else:
        stream.write('    TEMPORAL_DERIVATIVES: DYNAMIC\n')
    if nlgeom:
        stream.write('    NLGEOM:               ON\n')
    else:
        stream.write('    NLGEOM:               OFF\n')
    stream.write('    THERMAL_ANALYSIS:     OFF\n')
    stream.write('  END_PROBLEM_DEFINITION\n')
    stream.write('  PROPERTIES\n')
    stream.write('    MATERIAL          = 1\n')
    stream.write(f'    DENSITY           = {rhom:1.4e}\n' )
    if matModel == 'Elastic':
        stream.write('    CONSTITUTIVE_MODEL: ISOTROPIC \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f}\n')
    elif matModel == 'Harli':
        stream.write('    CONSTITUTIVE_MODEL: HARLI \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f} {sigY0:1.4e} {H:1.4f} {beta:1.4f}\n')
    elif matModel == 'Melro':
        stream.write('    CONSTITUTIVE_MODEL: MELRO, CLASSICAL \\ \n')
        stream.write(f'      {E:1.4e} {nu:1.4f} {alpha:1.4e} {nup:1.4f} {YT:1.4f} {YC:1.4f} {Gc:1.4f} {eta_visco:1.1e} {dmax:1.4f} {1} {1.0e-4:1.1e} {200}\n')
    elif matModel == 'Nguyen':
        stream.write('    CONSTITUTIVE_MODEL: NGUYEN \\ \n')
        stream.write(f'      {order:d} {K:1.4f} {G:1.4f} {alpha:1.4f} {vp:1.4f} {eta:1.4f} {p:1.4f} \\ \n')
        stream.write(f'      {sigc0:1.4f} {c0:1.4f} {Hc0:1.4f} {hc:1.4f} \\ \n')
        stream.write(f'      {sigt0:1.4f} {t0:1.4f} {Ht0:1.4f} {ht:1.4f} \\ \n')
        stream.write(f'      {hb0:1.4f} {hb1:1.4f} {hb2:1.4f} {hb3:1.4f} \\ \n')
        stream.write(f'      {K1:1.4f} {K2:1.4f} {K3:1.4f} {K4:1.4f} {K5:1.4f} {K6:1.4f} {K7:1.4f} {K8:1.4f} \\ \n')
        stream.write(f'      {k1:1.4f} {k2:1.4f} {k3:1.4f} {k4:1.4f} {k5:1.4f} {k6:1.4f} {k7:1.4f} {k8:1.4f} \\ \n')
        stream.write(f'      {G1:1.4f} {G2:1.4f} {G3:1.4f} {G4:1.4f} {G5:1.4f} {G6:1.4f} {G7:1.4f} {G8:1.4f} \\ \n')
        stream.write(f'      {g1:1.4f} {g2:1.4f} {g3:1.4f} {g4:1.4f} {g5:1.4f} {g6:1.4f} {g7:1.4f} {g8:1.4f}\n')
    stream.write('    MATERIAL          = 2\n')
    stream.write(f'    DENSITY           = {rhof:1.4e}\n' )
    stream.write('    CONSTITUTIVE_MODEL: ORTHOTROPIC \\ \n')
    stream.write(f'      {E11:1.4e} {E22:1.4e} {E22:1.4e} {nu12:1.4f} {nu12:1.4f} {nu23:1.4f} {G12:1.4e} {G12:1.4e} {G23:1.4e}\n')
    if kfl_coh == True:
        stream.write(f'    MATERIAL          = {nmate}\n')
        stream.write(f'    DENSITY           = {rhoc:1.4e} {Kp:1.1e}\n')
        #stream.write('    COHESIVE_MODEL: TURON, CURRENT, ANALYTICAL \\ \n')
        #stream.write(f'      {GIc:1.5f} {GIIc:1.5f} {tauI:1.5f} {tauII:1.5f} {etaBK:1.3f} {Kp:1.2e} {etaCoh:1.3e} {0.0:1.1f} {dmaxCoh:1.6f} {1.0:1.1f}\n')
        if scheme == 'Explicit':
            stream.write('    COHESIVE_MODEL: TURON, ORIGINAL \\ \n')
        else:
            stream.write('    COHESIVE_MODEL: TURON, ORIGINAL, ANALYTICAL \\ \n')
        stream.write(f'      {GIc:1.5f} {GIIc:1.5f} {tauI:1.5f} {Kp:1.2e} {etaBK:1.3f} {etaCoh:1.3e} {0.0:1.4f} {dmaxCoh:1.6f} {0.0:1.1f} {1.0:1.1f}\n')
    stream.write('  END_PROPERTIES\n')
    stream.write('  PARAMETERS\n')
    stream.write('    CSYS_MATERIAL: FIELD= 1, VECTORS\n')
    stream.write('  END_PARAMETERS\n')
    stream.write('END_PHYSICAL_PROBLEM\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('NUMERICAL_TREATMENT\n')
    if scheme == 'Implicit':
        stream.write('  TIME_TREATMENT:       IMPLICIT\n')
        if analysis == 'Dynamic':
            if moderateDissipation == True:
                stream.write('  TIME_INTEGRATION:     NEWMARK, NEWALPHA= 0.0, NEWBETA = 0.444, NEWGAMMA= 0.833\n')
            else:
                stream.write('  TIME_INTEGRATION:     NEWMARK, DAMPED\n')
        else:
            stream.write('  TIME_INTEGRATION:     NEWMARK\n')
        stream.write('  STEADY_STATE:         OFF\n')
        stream.write('  ALGEBRAIC_SOLVER\n')
        if kfl_coh == True or matModel == 'Melro' or matModel == 'Nguyen':
            stream.write('    SOLVER:             GMRES, KRYLOV= 300\n')
        else:
            stream.write('    SOLVER:             CG\n')
        stream.write('    CONVERGENCE:        ITERATIONS= 1000, TOLERANCE= 1.0E-7, ADAPTATIVE, RATIO= 1.0E-3\n')
        if BCtype == 'Linear' or BCtype == 'Standard' or BCtype == 'Dirichlet':
            stream.write('    PRECONDITIONER:     RAS, BLOCK\n')
        else:
            if kfl_coh == True or matModel == 'Melro' or matModel == 'Nguyen':
                stream.write('    PRECONDITIONER:     BLOCK_DIAGONAL\n')
                stream.write('    COARSE:             OFF\n')
            else:
                stream.write('    PRECONDITIONER:     DIAGONAL\n')
                stream.write('    COARSE:             OFF\n')
        stream.write('    OPTIONS:            ZERO_FIXITY\n')
        stream.write('    RESIDUAL:           RHS\n')
        if debug:
            stream.write('    OUTPUT:             CONVERGENCE\n')
        stream.write('  END_ALGEBRAIC_SOLVER\n')
        if kfl_dama == True:
            stream.write('  TIME_STEP_STRAGEGY:  ADAPTATIVE\n')
            stream.write('  DT_MIN= 1.0e-8\n')
            stream.write('  DT_MAX= 0.5\n')
            stream.write('  N_INN_TARGET= 15\n')
            stream.write('  ALPHA_INCREASE= 1.5\n')
        stream.write('  RESIDUAL:            STANDARD\n') 
        stream.write('  SAFETY_FACTOR=       1.0\n') 
        stream.write(f'  CONVERGENCE_TOLER=   {tolOuterDispl:1.4e}, {tolOuterForce:1.4e}\n')
        stream.write(f'  MAXIMUM_ITERATION=   {nMaxOuter}\n')
        stream.write('  ELMAT:               UNSYMMETRIC\n')
    else:
        stream.write('  TIME_TREATMENT:      EXPLICIT\n')
        stream.write('  TIME_INTEGRATION:    TCHAMWA_WIELGOSZ, PHITW= 1.033\n')
        stream.write('  STEADY_STATE:        OFF\n')
        stream.write(f'  MASS_SCALING=        {mscaling:1.4e}\n')      
        stream.write('  SAFETY_FACTOR=       0.9\n')
        stream.write('  ELEMENT_LENGTH:      VOLUME\n')
        stream.write('  TIME_STEP_STRAGEGY:  MIN_LENGTH, UPDATED\n')
    if vecto == True:
        stream.write('  VECTORIZED_ASSEMBLY: ON\n')
    else:
        stream.write('  VECTORIZED_ASSEMBLY: OFF\n')
    stream.write('END_NUMERICAL_TREATMENT\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('OUTPUT_&_POST_PROCESS\n')
    stream.write('  START_POSTPROCESS_AT: STEP= 0\n')
    if debug:
        stream.write('  POSTPROCESS PARTI\n')
        stream.write('  POSTPROCESS PMATE\n')
        stream.write('  POSTPROCESS FIXNO\n')
        stream.write('  POSTPROCESS BOCOD\n')
        stream.write('  POSTPROCESS PERIO\n')
        stream.write('  POSTPROCESS NPOIN\n')
        stream.write('  POSTPROCESS NELEM\n')
        stream.write('  POSTPROCESS BOSET\n')
        stream.write('  POSTPROCESS ELSET\n')
        stream.write('  POSTPROCESS AXIS1\n')
        stream.write('  POSTPROCESS AXIS2\n')
        stream.write('  POSTPROCESS AXIS3\n')
        stream.write('  POSTPROCESS ELNOR\n')
        stream.write('  POSTPROCESS STACK\n')
        stream.write('  POSTPROCESS PELCH\n')
        stream.write('  POSTPROCESS PELTY\n')
        stream.write('  POSTPROCESS BVESS\n')
        stream.write('  POSTPROCESS DISPL\n')
        if matModel == 'Melro':
            stream.write('  POSTPROCESS EQPLA\n')
            stream.write('  POSTPROCESS DAMAP\n')
        elif matModel == 'Harli':
            stream.write('  POSTPROCESS EQPLA\n')
        elif matModel == 'Nguyen':
            stream.write('  POSTPROCESS EQPLA\n')
        if kfl_coh == True:
            stream.write('  POSTPROCESS DCOHE\n')
    stream.write('  ELEMENT_SET\n')
    stream.write('    EPSXX\n')
    stream.write('    EPSYY\n')
    stream.write('    EPSZZ\n')
    stream.write('    EPSYZ\n')
    stream.write('    EPSXZ\n')
    stream.write('    EPSXY\n')
    stream.write('    SIGXX\n')
    stream.write('    SIGYY\n')
    stream.write('    SIGZZ\n')
    stream.write('    SIGYZ\n')
    stream.write('    SIGXZ\n')
    stream.write('    SIGXY\n')
    stream.write('$    DGR11\n')
    stream.write('$    DGR12\n')
    stream.write('$    DGR13\n')
    stream.write('$    DGR21\n')
    stream.write('$    DGR22\n')
    stream.write('$    DGR23\n')
    stream.write('$    DGR31\n')
    stream.write('$    DGR32\n')
    stream.write('$    DGR33\n')
    if matModel == 'Melro':
        stream.write('    EQPLA\n')
        stream.write('    DAMAP\n')
    if kfl_coh == True:
        stream.write('    DCOHE\n')
    stream.write('  END_ELEMENT_SET\n')
    stream.write('  MICROMECHANICS: ON\n')
    stream.write('    DROP_PERCENTAGE= 10\n')
    if iload == '11' or iload == 'ZZ' or iload == '11c' or iload == 'ZZc':
        icom = 3
    if iload == '22' or iload == 'XX' or iload == '22c' or iload == 'XXc':
        icom = 1
    if iload == '33' or iload == 'YY' or iload == '33c' or iload == 'YYc':
        icom = 2
    if iload == '23' or iload == '23s' or iload == '23p' or iload == 'XY':
        icom = 6
    if iload == '13' or iload == '13s' or iload == '13p' or iload == 'YZ':
        icom = 4
    if iload == '12' or iload == '12s' or iload == '12p' or iload == 'XZ':
        icom = 5
    stream.write(f'    STRESS= {icom}\n')
    stream.write('  END_MICROMECHANICS\n')
    stream.write('  MESSAGE_LIVE: ON\n')
    stream.write('END_OUTPUT_&_POST_PROCESS\n')
    stream.write('$-------------------------------------------------------------------\n')
    stream.write('BOUNDARY_CONDITIONS, TRANSIENT\n')
    if BCtype == 'Periodic':   # F prescribed (w/ periodicity) - only for Implicit schemes
        WriteAlyaBCtype1_3d(stream)
        
    elif BCtype == 'Linear':   # F prescribed (without periodicity) - Implicit/Explicty schemes
        WriteAlyaBCtype2_3d(stream,iload)

    elif BCtype == 'Standard': # U prescribed (without periodicity) - Implicit/Explicit schemes
        WriteAlyaBCtype3_3d(stream,iload)

    elif BCtype == 'Hybrid':   # U prescribed (w/ periodicity) - Only for Implicit schemes
        WriteAlyaBCtype4_3d(stream,iload)
        
    stream.write('END_BOUNDARY_CONDITIONS\n')
    stream.write('$-------------------------------------------------------------------\n')
    
    stream.close()

    

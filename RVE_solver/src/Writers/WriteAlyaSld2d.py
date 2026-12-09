#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  This file is part of RVEtool.
#
#  RVEtool is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  RVEtool is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with RVEtool. If not, see <https://www.gnu.org/licenses/>.
#
from RVE_solver.src.Writers.WriteAlyaBCtype1 import WriteAlyaBCtype1_2d 
from RVE_solver.src.Writers.WriteAlyaBCtype2 import WriteAlyaBCtype2_2d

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
    if kfl_dama:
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

    

    

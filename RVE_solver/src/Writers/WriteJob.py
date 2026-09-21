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

def writeJobMN5(file, jobName, totalCPUTimeInHours, queueName, CPUS, account):
    """ Runner queueMN5.sh file
    """

    # Compatibility between files
    if queueName == 'debug':
       queueName = 'gp_debug'
    if queueName == 'bsc_case':
       queueName = 'gp_bsccase' 
    
    stream = open(file, 'w')

    stream.write('#!/bin/bash\n')
    stream.write('#\n')
    stream.write('#  Submit jobs in MN5\n')
    stream.write('#     sbatch < job.sh\n')
    stream.write('#\n')
    stream.write(f'#SBATCH --job-name={jobName}\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write(f'#SBATCH --ntasks={CPUS}\n')
    stream.write('#SBATCH --cpus-per-task=1\n')
    stream.write('#SBATCH --ntasks-per-node=112\n')
    stream.write('##SBATCH --constraint=highmem\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('# Load modules for the executable\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load gcc/13.2.0 openmpi/4.1.5-gcc\n')
    stream.write('#\n')
    stream.write('ALYAPATH="/gpfs/projects/bsc01/alya/builds/Alya_mn5gcc.x"\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('# Launches ALYA\n')
    stream.write('#\n')
    stream.write('srun $ALYAPATH $PROBLEMNAME\n')
    
    stream.close()

    return

def writeJobNO4(file, jobName, totalCPUTimeInHours, queueName, CPUS, account):
    """ Runner queueNO4.sh file
    """

    # Compatibility between files
    if queueName == 'gp_debug':
       queueName = 'debug'
    if queueName == 'gp_bsccase':
       queueName = 'bsc_case'
       
    stream = open(file, 'w')

    stream.write('#!/bin/bash\n')
    stream.write('#\n')
    stream.write('#  Submit jobs in NO4\n')
    stream.write('#     sbatch < job.sh\n')
    stream.write('#\n')
    stream.write(f'#SBATCH --job-name={jobName}\n')
    stream.write('#SBATCH --chdir=.\n')
    stream.write('#SBATCH --error=%j.err\n')
    stream.write('#SBATCH --output=%j.out\n')
    stream.write(f'#SBATCH --account={account}\n')
    stream.write(f'#SBATCH --qos={queueName}\n')
    stream.write(f'#SBATCH --ntasks={CPUS}\n')
    stream.write('#SBATCH --cpus-per-task=1\n')
    stream.write('#SBATCH --ntasks-per-node=48\n')
    stream.write('##SBATCH --constraint=highmem\n')
    stream.write(f'#SBATCH --time={totalCPUTimeInHours}:00:00\n')
    stream.write('#\n')
    stream.write('# Load modules for the executable\n')
    stream.write('#\n')
    stream.write('module purge\n')
    stream.write('module load gcc/11.2.0_binutils openmpi/4.1.2\n')
    stream.write('#\n')
    stream.write('ALYAPATH="/gpfs/projects/bsc01/alya/builds/Alya_no4gcc.x"\n')
    stream.write(f'PROBLEMNAME={jobName}\n')
    stream.write('#\n')
    stream.write('# Launches ALYA\n')
    stream.write('#\n')
    stream.write('srun $ALYAPATH $PROBLEMNAME\n')
    
    stream.close()

    return

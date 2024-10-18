from pycompss.api.task import task
from pycompss.api.mpi import mpi
from pycompss.api.on_failure import on_failure
from pycompss.api.parameter import *

import os
import shutil
import sys

#alya_runner = os.environ.get("ALYA_RUNNER","srun")
alya_runner = os.environ.get("ALYA_RUNNER","mpirun")
alya_procs=int(os.environ.get("ALYA_PROCS", "112"))
alya_ppn=int(os.environ.get("ALYA_PPN", "112"))
alya_timeout=int(os.environ.get("ALYA_TIMEOUT", "10200"))
if alya_procs < alya_ppn:
    alya_ppn=alya_procs

@on_failure(management='IGNORE')
@mpi(runner=alya_runner, binary="$ALYA_BIN", args="{{name}} ", processes=alya_procs, processes_per_node=alya_ppn, working_dir="{{wdir}}")
@task(returns=1, time_out=alya_timeout)
def alya(name, wdir, **kwargs):
    pass

if __name__ == '__main__':
    experiments_dir = sys.argv[1]
    load_cases = ['11','22','33','23','13','12'] 
    for case_name in os.listdir(experiments_dir):
        wdir = os.path.join(experiments_dir,case_name)
        for iload in load_cases:
            iloaddir = os.path.join(wdir,case_name+'-'+iload)
            alya(case_name+'-'+iload, iloaddir)


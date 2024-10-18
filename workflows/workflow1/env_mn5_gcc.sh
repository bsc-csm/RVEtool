export ALYA_PROCS=7
export ALYA_PPN=112
export ALYA_TIMEOUT=12000  # Sec
export ALYA_RUNNER=mpirun

#GCC
export ALYA_BIN=/gpfs/projects/bsc01/alya/builds/Alya_mn5gcc.x
module purge
# python modules
module load intel impi mkl hdf5 python/3.12.1
module unload intel impi
# alya modules
module load gcc/13.2.0 openmpi/4.1.5-gcc
# gmsh modules
module load intel gmsh/4.12.2
# COMPSs module
module load COMPSs/3.3.1

export COMPSS_MPIRUN_TYPE=ompi

export PYTHONPATH=/gpfs/projects/bsce81/alya/tests/UDG/pips/python3.12/site-packages:$PYTHONPATH


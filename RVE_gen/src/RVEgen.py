import os
import shutil

def RVE_gen_start(JobName, gen_output, input_file_path, params):


    if params['NPZfile']:
        print('Reading from existing files ...')
        NPZfilePath = os.path.join(input_file_path, JobName + '.npz')
        shutil.copy(NPZfilePath, gen_output)
    else:
        print('RVE generator: XXX ...')

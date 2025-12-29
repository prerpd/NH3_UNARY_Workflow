#import matplotlib
#matplotlib.use("pdf")
import os
import shutil
from glob import glob

#import matplotlib.pyplot as plt
import numpy as np
import signac
#from scipy import stats

#from matplotlib.ticker import MaxNLocator
#from matplotlib.ticker import StrMethodFormatter, NullFormatter, MultipleLocator
#import matplotlib.gridspec as gridspec
#import matplotlib.ticker as mtick
#from matplotlib.ticker import FormatStrFormatter

#from matplotlib.ticker import ScalarFormatter

#from matplotlib import rc
#rc('font',**{'family':'sans-serif','sans-serif':['Helvetica']})
#rc('font',**{'family':'serif','serif':['Times']})
#rc('text', usetex=True)

import subprocess

def python_grep(filename, keyword):
    nsteps = []
    with open(filename, 'r') as f:
        for line in f.readlines():
            if keyword in line:
                print(line)
                nsteps.append(get_nsteps(line))

    return np.sum(nsteps)

def get_nsteps(line):
    line = line.split()
    return float(line[-1])

def main():

    colors = {}
    colors[1] = "cyan"
    colors[2] = "magenta"
    colors[3] = "cyan"
    colors[4] = "magenta"
    colors[5] = "cyan"
    colors[6] = "magenta"
    colors[7] = "cyan"
    colors[8] = "magenta"
    MCC = 50000
    data_path = "pmswap_data"
    if os.path.exists(data_path):
        shutil.rmtree(data_path)
    os.makedirs(data_path)
    # delete the folder manually

    os.chdir(data_path)

    project = signac.get_project()
    print("test")
    print(project)
    for (
        temperature,
    ), group in project.groupby(
        (
            "T",
        )
    ):

        print("-----------------------------------------------------")
        print(
            temperature,
        )
        if not os.path.isdir(
            "{}K".format(
                temperature,
            )
        ):

            os.makedirs(
                "{}K".format(
                    temperature,
                )
            )
        os.chdir(
            "{}K".format(
                temperature,
            )
        )
        base_dir = os.getcwd()
        mw_h2 = 2
        mw_h2o = 18
        NA =  6.02214076 * 1e23


         
        for job in group:
            print(job)
            os.chdir(job.ws)
            #print(os.listdir())
            #print(os.getcwd())
            seed = job.sp.seed
            if seed!=1:
                os.chdir(base_dir)
                continue
            run_file = "run.equil0"
            total_swaps = python_grep(run_file, "between box 1 and 2 into")     
            print("pmswap = {}, nstep = {}, total_swaps = {} ".format(job.sp.PMSWAP, job.sp.NSTEPEQUIL, total_swaps))
            updated_pmswap = job.sp.PMSWAP*job.sp.NSTEPEQUIL/total_swaps
            print("updated pmswap is {}".format(updated_pmswap))
            os.chdir(base_dir)
            

        os.chdir("..")

if __name__ == "__main__":
    main()


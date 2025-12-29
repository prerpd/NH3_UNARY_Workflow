import matplotlib
matplotlib.use("pdf")
import os
import shutil
from glob import glob

import matplotlib.pyplot as plt
import numpy as np
import signac
from scipy import stats

from matplotlib.ticker import MaxNLocator
from matplotlib.ticker import StrMethodFormatter, NullFormatter, MultipleLocator
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mtick
from matplotlib.ticker import FormatStrFormatter

from matplotlib.ticker import ScalarFormatter

from matplotlib import rc
#rc('font',**{'family':'sans-serif','sans-serif':['Helvetica']})
#rc('font',**{'family':'serif','serif':['Times']})
#rc('text', usetex=True)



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
    MCC = 3000
    data_path = "analysis_data_equil"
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


        box1density_list = {}
        box2density_list = {}
        box1l_list = {}
        box2l_list = {}
        box1nh2o_list = {}
        box2nh2o_list = {}

        seedlist = []

         
        for job in group:
            print(job)
            seed = job.sp.seed
            seedlist.append(seed)
            fort12file = job.ws +"/overallfort.12.equil"
            data = np.genfromtxt(fort12file, skip_header = 0)
            box1data = data[::2, :]
            box2data = data[1::2, :]
        
            box1sidelength = box1data[:,0]
            box2sidelength = box2data[:,0]
        
            box1nh2o = box1data[:, -1]
        
            box2nh2o = box2data[:, -1]
        
            box1density = ( box1nh2o*mw_h2o)/1e6/(NA*1e-30*box1sidelength**3) #g/ml
            box2density = ( box2nh2o*mw_h2o)/1e6/(NA*1e-30*box2sidelength**3) #g/ml
        
        
            box1density_list[seed] = box1density
            box2density_list[seed] = box2density
            box1l_list[seed] = box1sidelength
            box2l_list[seed] = box2sidelength
            box1nh2o_list[seed] = box1nh2o
            box2nh2o_list[seed] = box2nh2o

        

        avg_list = []


        #plotting densities

        fig, axs = plt.subplots(1, 1, sharex=False, sharey=False,figsize=(3,3))
        ax1 = axs

        for seed in seedlist:
        
            ax1.plot(box1density_list[seed], label = "Seed = "+ str(seed), color = colors[seed])


            avg_list.append(np.mean(box1density_list[seed]))


        avg = np.mean(avg_list)
        print("avg_box1_dens is ", avg)
        
        avg_list = []
        for seed in seedlist:
        
            ax1.plot(box2density_list[seed], '--', color = colors[seed])
            avg_list.append(np.mean(box2density_list[seed]))
        ax1.legend(frameon=True, loc='best', ncol=1, fontsize=9, labelspacing=0.05)
        ax1.set_xlabel("MCC")
        ax1.set_ylabel(r"$\rho$ / $\mathrm{g/ml}$")


        #axes limits
        
        ax1.set_xlim([0,MCC])
        ax1.set_ylim([0,1])
        
        ax1.yaxis.set_major_locator(plt.MaxNLocator(4))
        
        #adjusting ticks
        
        for ax  in [ax1]:
            ax.xaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))
            ax.yaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))


        plt.tight_layout()
        plt.savefig("density.pdf")
        plt.close()
        avg = np.mean(avg_list)
        print("avg_box2_dens is ", avg)
        

###################################################

        #box length

        avg_list = []
        fig, axs = plt.subplots(1, 1, sharex=False, sharey=False,figsize=(3,3))
        ax1 = axs

        for seed in seedlist:

            ax1.plot(box1l_list[seed], label = "Seed = "+ str(seed), color = colors[seed])


            avg_list.append(np.mean(box1l_list[seed]))


        avg = np.mean(avg_list)
        print("avg_box1_l is ", avg)

        avg_list = []
        for seed in seedlist:

            ax1.plot(box2l_list[seed], '--', color = colors[seed])
            avg_list.append(np.mean(box2l_list[seed]))
        #ax1.legend(frameon=True, loc='best', ncol=1, fontsize=9, labelspacing=0.05)
        ax1.set_xlabel("MCC")
        ax1.set_ylabel(r"$L$ / $\mathrm{\AA}$")


        #axes limits

        ax1.set_xlim([0,MCC])
        ax1.set_ylim([15,30])

        ax1.yaxis.set_major_locator(plt.MaxNLocator(4))

        #adjusting ticks

        for ax  in [ax1]:
            ax.xaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))
            ax.yaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))


        plt.tight_layout()
        plt.savefig("L.pdf")
        plt.close()
        avg = np.mean(avg_list)
        print("avg_box2_L is ", avg)

###################################################




        #N

        fig, axs = plt.subplots(1, 1, sharex=False, sharey=False,figsize=(3,3))
        ax1 = axs

        for seed in seedlist:


            ax1.plot(box1nh2o_list[seed], label = "Seed = "+ str(seed), color = colors[seed])



        #ax1.legend(frameon=True, loc='best', ncol=1, fontsize=9, labelspacing=0.05)
        ax1.set_xlabel("MCC")
        ax1.set_ylabel("$N$")


        #axes limits

        ax1.set_xlim([0,MCC])
        ax1.set_ylim([0,100])

        ax1.yaxis.set_major_locator(plt.MaxNLocator(4))

        #adjusting ticks

        for ax  in [ax1]:
            ax.xaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))
            ax.yaxis.set_minor_locator(matplotlib.ticker.AutoMinorLocator(2))


        plt.tight_layout()
        plt.savefig("N.pdf")
        plt.close()

 




        os.chdir("..")

if __name__ == "__main__":
    main()


import signac
import numpy as np
#import unyt as u


def init_project():


    rcut1 = 14


    # Initialize project
    project = signac.init_project("test1")

    #List of zeolite structures

    zeo_list = [
        'MFI-1',
    ]

    # Define temperature
    temperatures = [
        323,
        373,
    ]
    # Define pressure
    pressures = [
4.00E-01,
8.00E-01,

] #* u.MPa


    #NMOL
    n_molecule_type = 1

    n_molecule_list = ['NH3']

    n_molecules =  [

[0,  0, 0, 0, 0, 0, 0, 1500],
#[0,     1500, 0, 0, 0, 0, 0, 0 ],
#[0,     0, 1500, 0, 0, 0, 0, 0 ],
#[0,     0, 0, 1500, 0, 0, 0, 0],
#[0,     0, 0, 0, 1500, 0, 0, 0 ],
#[0,     0, 0, 0, 0, 1500, 0, 0 ],
#[0,     0, 0, 0, 0, 0, 1500, 0],

]

    # Seeds
    seeds = list(range(1,5))
    #box_lengths, 1 of each pressure
    boxl = [
300.8,
250.3,
]

    #pmswap, 1 of each pressure
    pmswap = [
0.1,
0.1,
]

    pmswapm = [
[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00],
#[0.00,  1.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 1.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 1.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 1.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 1.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 1.00, 0.00],
]


    pmtra = [round(i+(1-i)/2,4) for i in pmswap]

    pmtram = [
[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00],
#[0.00,  1.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 1.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 1.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 1.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 1.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 1.00, 0.00],
]

    pmrotm = [
[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00],
#[0.00,  1.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 1.00, 0.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 1.00, 0.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 1.00, 0.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 1.00, 0.00, 0.00],
#[0.00,  0.00, 0.00, 0.00, 0.00, 0.00, 1.00, 0.00],
]


    nsteppreeq = [5000]*len(pressures)

    nstepequil = [10000]*len(pressures)

    nstepprod = [10000]*len(pressures)

    for izeo in zeo_list:
        for i, pressure in enumerate(pressures):
            for temperature in temperatures:
                for imol in range(n_molecule_type):
                    for seed in seeds:
                        # Define the state point
                        state_point = {
                            "PRESSURE": float(pressure),
                            "TEMPERATURE": float(temperature),
                            "SEED": seed,
                            "MOLTYPE":n_molecule_list[imol],
                            "ZB1":n_molecules[imol][0],
                            "ZB2":n_molecules[imol][1],
                            "ZB3":n_molecules[imol][2],
                            "ZB4":n_molecules[imol][3],
                            "ZB5":n_molecules[imol][4],
                            "NB6":n_molecules[imol][5],
                            "NB7":n_molecules[imol][6],
                            "NB8":n_molecules[imol][7],
                            "PMSWAP6":pmswapm[imol][5],
                            "PMSWAP7":pmswapm[imol][6],
                            "PMSWAP8":pmswapm[imol][7],
                            "PMTRA5":pmtram[imol][4],
                            "PMTRA6":pmtram[imol][5],
                            "PMTRA7":pmtram[imol][6],
                            "PMTRA8":pmtram[imol][7],
                            "PMROT5":pmrotm[imol][4],
                            "PMROT6":pmrotm[imol][5],
                            "PMROT7":pmrotm[imol][6],
                            "PMROT8":pmrotm[imol][7],
                            "PMSWAP":pmswap[i],
                            "PMTRA": pmtra[i],
                            "BOX2L":boxl[i],
                            "NSTEPEQUIL":nstepequil[i],
                            "NSTEPPROD":nstepprod[i],
                            "RCUT1":rcut1,
                            "NSTEPPREEQ":nsteppreeq[i],
                            "ZEO_NAME":izeo
    
                        }
    
                        job = project.open_job(state_point)
                        job.init()


if __name__ == "__main__":
    init_project()
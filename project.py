"""Setup for signac, signac-flow, signac-dashboard for running MCCCS-MN simulations for the reproducibility study."""
import fileinput
import math
from operator import ne
import os
import pathlib
from re import L
import shutil
from glob import glob

import flow
from flow import FlowProject, environments
from flow.environment import DefaultSlurmEnvironment


class Project(flow.FlowProject):
    """Subclass of FlowProject to provide custom methods and attributes."""

    def __init__(self):
        super().__init__()



ex = Project.make_group(name="ex")

class Msi(DefaultSlurmEnvironment):  # Grid(StandardEnvironment):
    """Subclass of DefaultSlurmEnvironment for Siepmann group cluster."""

    # metropolis.chem.umn.edu
    hostname_pattern = r".*\.msi\.umn\.edu"
    template = "msi.sh"

def mc3s_exec():
    """Return the path of MCCCS-MN executable."""
    return "/users/8/prern003/Software/MCCCS_MN/MCCCS-MN/exe-20250625/src/topmon"


def print_running_string(job, step):
    """Print details about the stage that is starting."""
    print(
        "Running {} for {} molecule and {} zeolite , Pressure= {} MPa, Temperature={},  replica = {}.".format(
            step,
            job.sp.MOLTYPE,
            job.sp.ZEO_NAME,
            job.sp.PRESSURE,
            job.sp.TEMPERATURE,
            job.sp.SEED,
        )
    )


def print_completed_string(job, step):
    """Print details about the stage that just completed."""
    print(
        "Completed {} for {} molecule and {} zeolite , Pressure= {} MPA, Temperature={},  replica = {}.".format(
            step,
            job.sp.MOLTYPE,
            job.sp.ZEO_NAME,
            job.sp.PRESSURE,
            job.sp.TEMPERATURE,
            job.sp.SEED,
        )
    )


"""Setting progress label"""


@Project.label
def has_fort_files(job):
    """Check if the job has all four equired fort.4 files."""
    return (
        job.isfile("fort.4.preeq")
        and job.isfile("fort.4.eqrcut")
        and job.isfile("fort.4.equil")
        and job.isfile("fort.4.prod")
    )

@Project.label
def has_input_struc_files(job):
    """Check if the job has all four equired fort.4 files."""
    return (
        job.isfile("input_struc.xyz")
    )

@Project.label
def has_zeolite_files(job):
    """Check if the job has all four equired fort.4 files."""
    zeo_file = job.sp.ZEO_NAME
    cif_file = zeo_file + '.cif'
    ztb_file = zeo_file + '.ztb'
    return (
        job.isfile(cif_file)
        and job.isfile(ztb_file)
    )


@Project.label
def has_topmon(job):
    """Check if the job has a topmon (FF) file."""
    return job.isfile("topmon.inp")


@Project.label
def files_ready(job):
    """Check if the keywords in the fort.4 files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.files_ready = False
    file_names = ["preeq", "eqrcut", "equil", "prod"]
    keywords = [
        "NMOLTY",
        "SEED",
        "NCHAIN",
        "ZB1",
        "ZB2",
        "ZB3",
        "ZB4",
        "ZB5",
        "NB6",
        "NB7",
        "NB8",
        "PRESSURE",
        "TEMPERATURE",
        "BOX2INIX",
        "RCUT1",
        "DSHIFT",
        "NSTEPPREEQ",
        "NSTEPEQUIL",
        "NSTEPPROD",
        "PMVOL",
        "PMSWAP",
        "PMTRA",
        "PMSWAP6",
        "PMSWAP7",
        "PMSWAP8",
        "PMTRA5",
        "PMTRA6",
        "PMTRA7",
        "PMTRA8",
        "PMROT5",
        "PMROT6",
        "PMROT7",
        "PMROT8"
    ]

    c = 0
    for name in file_names:
        file_name = job.fn(f"fort.4.{name}")
        i = 0
        if not job.isfile(f"fort.4.{name}"):
            continue
        for i in range(len(keywords)):
            with open(file_name) as myfile:
                if keywords[i] in myfile.read():
                    c += 1
    if c == 0:
        job.doc.files_ready = True

    return job.doc.files_ready

@Project.label
def fort_preeq_files_ready(job):
    """Check if the keywords in the fort.4 files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.fort_preeq_files_ready = False
    name = "preeq"#, "eqrcut", "equil", "prod"]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    c = 0
    file_name = job.fn(f"fort.4.{name}")
    for i in range(len(keywords)):
        with open(file_name) as myfile:
            if keywords[i] in myfile.read():
                c += 1
    if c == 0:
        job.doc.fort_preeq_files_ready = True

    return job.doc.fort_preeq_files_ready


@Project.label
def fort_eqrcut_files_ready(job):
    """Check if the keywords in the fort.4 files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.fort_eqrcut_files_ready = False
    name = "eqrcut"#, "eqrcut", "equil", "prod"]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    c = 0
    file_name = job.fn(f"fort.4.{name}")
    for i in range(len(keywords)):
        with open(file_name) as myfile:
            if keywords[i] in myfile.read():
                c += 1
    if c == 0:
        job.doc.fort_eqrcut_files_ready = True

    return job.doc.fort_eqrcut_files_ready

@Project.label
def fort_equil_files_ready(job):
    """Check if the keywords in the fort.4 files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.fort_equil_files_ready = False
    name = "equil"#, "eqrcut", "equil", "prod"]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    c = 0
    file_name = job.fn(f"fort.4.{name}")
    for i in range(len(keywords)):
        with open(file_name) as myfile:
            if keywords[i] in myfile.read():
                c += 1
    if c == 0:
        job.doc.fort_equil_files_ready = True

    return job.doc.fort_equil_files_ready

@Project.label
def fort_prod_files_ready(job):
    """Check if the keywords in the fort.4 files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.fort_prod_files_ready = False
    name = "prod"#, "eqrcut", "equil", "prod"]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    c = 0
    file_name = job.fn(f"fort.4.{name}")
    for i in range(len(keywords)):
        with open(file_name) as myfile:
            if keywords[i] in myfile.read():
                c += 1
    if c == 0:
        job.doc.fort_prod_files_ready = True

    return job.doc.fort_prod_files_ready


@Project.label
def topmon_files_ready(job):
    """Check if the keywords in the topmon files have been replaced."""
    # Link: https://stackoverflow.com/questions/32749350/check-if-a-string-is-in-a-file-with-python
    job.doc.topmon_files_ready = False
    keywords = [
        "ZEO_NAME",
    ]
    file_name = job.fn("topmon.inp")
    c = 0
    for i in range(len(keywords)):
        with open(file_name) as myfile:
            if keywords[i] in myfile.read():
                c += 1
    if c == 0:
        job.doc.topmon_files_ready = True

    return job.doc.topmon_files_ready




@Project.label
def equil_replicate_set(job):
    """Check if number of equil replicates done has been set."""
    try:
        return isinstance(job.doc.equil_replicates_done, int)
    except AttributeError:
        return False


@Project.label
def replicate_set(job):
    """Check if number of replicates for prod has been set."""
    return (job.doc.get("num_prod_replicates") == 2) and isinstance(
        job.doc.get("prod_replicates_done"), int
    ) and (job.doc.get("num_equil_replicates") == 1) and isinstance(
        job.doc.get("equil_replicates_done"), int
    )



@Project.label
def all_equil_replicates_done(job):
    """Check if all equil replicate simulations completed."""
    try:
        a = job.doc.get("equil_replicates_done")
        b = job.doc.get("num_equil_replicates")
        if a >= b:
            print("equil  complete for {} job".format(job))
        return a >= b
    except (AttributeError, KeyError, TypeError) as e:
        return False


@Project.label
def all_prod_replicates_done(job):
    """Check if all prod replicate simulations completed."""
    try:
        a = job.doc.get("prod_replicates_done")
        b = job.doc.get("num_prod_replicates")
        if a >= b:
            print("simulation complete for {} job".format(job))
        return a >= b
    except (AttributeError, KeyError, TypeError) as e:
        return False




@Project.label
def preeq_finished(job):
    """Check if melt stage is finished."""
    step = "preeq"
    run_file = job.fn(f"/run.{step}")
    if job.isfile(f"run.{step}"):
        with open(run_file) as myfile:
            return "Program ended" in myfile.read()
    else:
        return False

@Project.label
def eqrcut_finished(job):
    """Check if melt stage is finished."""
    step = "eqrcut"
    run_file = job.fn(f"/run.{step}")
    if job.isfile(f"run.{step}"):
        with open(run_file) as myfile:
            return "Program ended" in myfile.read()
    else:
        return False


@Project.label
def equil_finished(job):
    """Check if equil stage is finished."""
    try:

        step = "equil" + str(job.doc.equil_replicates_done - 1)
    except (KeyError, AttributeError):
        step = "equil" + "0"

    run_file = job.fn(f"/run.{step}")
    if job.isfile(f"run.{step}"):
        with open(run_file) as myfile:
            return "Program ended" in myfile.read()
    else:
        return False




@Project.label
def prod_finished(job):
    """Check if prod stage is finished."""
    try:

        step = "prod" + str(job.doc.prod_replicates_done - 1)
    except (KeyError, AttributeError):
        step = "prod" + "0"
    run_file = job.fn(f"/run.{step}")
    if job.isfile(f"run.{step}"):
        with open(run_file) as myfile:
            return "Program ended" in myfile.read()
    else:
        return False


"""Setting up workflow operation"""


@Project.post(equil_replicate_set)
@Project.operation
def set_equil_replicates(job):
    """Copy the files for simulation from engine_input folder."""
    print("equil replicates set for job {}".format(job))
    job.doc.equil_replicates_done = 0
    job.doc.num_equil_replicates = 1

@Project.post(replicate_set)
@Project.operation
def set_prod_replicates(job):
    """Copy the files for simulation from engine_input folder."""
    print("prod replicates set for job {}".format(job))
    job.doc.num_prod_replicates = 2
    job.doc.prod_replicates_done = 0


@ex
@Project.post(has_fort_files)
@Project.operation
def copy_files(job):
    """Copy the files for simulation from engine_input folder."""
    print("Copying files from the root directory to workspace.")
    for file in glob(
        Project().root_directory()
        + "/src/fort.4.*"
    ):
        shutil.copy(file, job.workspace() + "/")

@ex
@Project.post(has_input_struc_files)
@Project.operation
def copy_input_struc_files(job):
    """Copy the files for simulation from engine_input folder."""
    print("Copying files from the root directory to workspace.")
    for file in glob(
        Project().root_directory()
        + "/src/input_struc.xyz"
    ):
        shutil.copy(file, job.workspace() + "/")

@ex
@Project.post(has_zeolite_files)
@Project.operation
def copy_zeo_files(job):
    """Copy the zeolites cif and ztb files for simulation from source folder."""
    print("Copying files from the root directory to workspace.")
    zeo_file = job.sp.ZEO_NAME
    cif_file = zeo_file + '.cif'
    ztb_file = zeo_file + '.ztb'
    for file in glob(
        Project().root_directory()
        + "/src/structures/" + zeo_file + ".cif"
    ):
        os.symlink(file, job.fn( cif_file))
    for file in glob(
        Project().root_directory()
        + "/src/structures/" + zeo_file + ".ztb"
    ):
        os.symlink(file, job.fn(ztb_file))


@ex
@Project.post(has_topmon)
@Project.operation
def copy_topmon(job):
    """Copy topmon.inp from root directory to mcccs directory."""
    print("Copying topmon.")
    #shutil.copy(
    #    Project().root_directory()
    #    + "/src/input_struc.xyz",
    #    job.workspace() + "/",
    #)

    shutil.copy(
        Project().root_directory()
        + "/src/topmon.inp",
        job.workspace() + "/",
    )


@ex
@Project.pre(has_topmon)
@Project.post(topmon_files_ready)
@Project.operation
def replace_keyword_topmon_files_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")
    zeo_name = job.sp.ZEO_NAME

    variables = [
        zeo_name,
    ]
    keywords = [
        "ZEO_NAME"
    ]
    file_name = job.fn("topmon.inp")
    i = 0
    for i in range(len(variables)):
        with fileinput.FileInput(file_name, inplace=True) as file:
            for line in file:
                print(line.replace(keywords[i], str(variables[i])), end="")


@ex
@Project.pre(has_fort_files)
@Project.post(files_ready)
@Project.operation
def replace_keyword_fort_files_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")
    file_names = ["preeq", "eqrcut", "equil", "prod"]

    nmolty = 8
    seed = job.sp.SEED
    pressure = job.sp.PRESSURE
    temperature = job.sp.TEMPERATURE

    #number of MC cycles
    nsteppreeq = job.sp.NSTEPPREEQ
    nstepequil = job.sp.NSTEPEQUIL
    nstepprod = job.sp.NSTEPPROD

    #number of molecules of each type and total number of molecules
    n1 = job.sp.ZB1
    n2 = job.sp.ZB2
    n3 = job.sp.ZB3
    n4 = job.sp.ZB4
    n5 = job.sp.ZB5
    n6 = job.sp.NB6
    n7 = job.sp.NB7
    n8 = job.sp.NB8
    nchaintot = n1+n2+n3+n4+n5+n6+n7+n8

    #Boxlenght definition for box 2
    #length1 = job.sp.box1l
    length2 = job.sp.BOX2L
    #inix1 =  math.ceil((n1)**(1/3))
    inix2 =  math.ceil((nchaintot)**(1/3))
    dshift = round((length2/inix2)/2, 1)
    rcut1 = job.sp.RCUT1
    rcut2 = round(length2 * 0.40, 1)

    #MC move probabilities
    pmvol = 2.5/(nchaintot)
    pmswap = job.sp.PMSWAP
    pmtra = job.sp.PMTRA

    pmswap6 = job.sp.PMSWAP6
    pmswap7 = job.sp.PMSWAP7
    pmswap8 = job.sp.PMSWAP8
    
    pmtra5 = job.sp.PMTRA5
    pmtra6 = job.sp.PMTRA6
    pmtra7 = job.sp.PMTRA7
    pmtra8 = job.sp.PMTRA8

    pmrot5 = job.sp.PMROT5
    pmrot6 = job.sp.PMROT6
    pmrot7 = job.sp.PMROT7
    pmrot8 = job.sp.PMROT8

    variables = [
        nmolty,
        seed,
        nchaintot,
        n1,
        n2,
        n3,
        n4,
        n5,
        n6,
        n7,
        n8,
        pressure,
        temperature,
        inix2,
        rcut1,
        dshift,
        nsteppreeq,
        nstepequil,
        nstepprod,
        pmswap6,
        pmswap7,
        pmswap8,
        pmtra5,
        pmtra6,
        pmtra7,
        pmtra8,
        pmrot5,
        pmrot6,
        pmrot7,
        pmrot8,
        pmvol,
        pmswap,
        pmtra,

    ]




    keywords = [
        "NMOLTY",
        "SEED",
        "NCHAIN",
        "ZB1",
        "ZB2",
        "ZB3",
        "ZB4",
        "ZB5",
        "NB6",
        "NB7",
        "NB8",
        "PRESSURE",
        "TEMPERATURE",
        "BOX2INIX",
        "RCUT1",
        "DSHIFT",
        "NSTEPPREEQ",
        "NSTEPEQUIL",
        "NSTEPPROD",
        "PMSWAP6",
        "PMSWAP7",
        "PMSWAP8",
        "PMTRA5",
        "PMTRA6",
        "PMTRA7",
        "PMTRA8",
        "PMROT5",
        "PMROT6",
        "PMROT7",
        "PMROT8",
        "PMVOL",
        "PMSWAP",
        "PMTRA",
    ]
    for name in file_names:
        file_name = job.fn(f"/fort.4.{name}")
        i = 0
        for i in range(len(variables)):
            with fileinput.FileInput(file_name, inplace=True) as file:
                for line in file:
                    print(line.replace(keywords[i], str(variables[i])), end="")


@ex
@Project.pre(has_fort_files)
@Project.pre(files_ready)
@Project.post(fort_preeq_files_ready)
@Project.operation
def replace_keyword_fort_preeq_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")
    name = "preeq" #, "eqrcut", "equil", "prod"]


    length2 = job.sp.BOX2L
    rcut2 = round(length2 * 0.40, 1)

    

    variables = [
        length2,
        rcut2,
    ]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    file_name = job.fn(f"fort.4.{name}")
    i = 0
    for i in range(len(variables)):
        with fileinput.FileInput(file_name, inplace=True) as file:
            for line in file:
                print(line.replace(keywords[i], str(variables[i])), end="")

@Project.pre(has_fort_files)
@Project.pre(has_topmon)
@Project.pre(has_input_struc_files)
@Project.pre(files_ready)
@Project.pre(topmon_files_ready)
@Project.pre(has_zeolite_files)
@Project.pre(fort_preeq_files_ready)
@Project.post(preeq_finished)
@Project.operation(directives={"walltime": 96})
def run_preeq(job):
    """Run pre_eq stage."""
    from subprocess import PIPE, Popen

    step = "preeq"
    """Run the pre_eq stage."""
    print_running_string(job, step)
    execommand = mc3s_exec()
    with job:
        shutil.copyfile("fort.4.{}".format(step), "fort.4")
        process = Popen(
            execommand,
            shell=True,
            universal_newlines=True,
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
        )
        output, error = process.communicate()
        print(output)
        shutil.move("fort.12", "fort.12.{}".format(step))
        shutil.move("box1config1a.xyz", "box1config1a.xyz.{}".format(step))
        shutil.move("run1a.dat", "run.{}".format(step))
        shutil.copy("config1a.dat", "fort.77")
        shutil.move("config1a.dat", "config1a.dat.{}".format(step))
        shutil.move("box1movie1a.xyz", "box1movie1a.{}.xyz".format(step))
        shutil.move("box2movie1a.xyz", "box2movie1a.{}.xyz".format(step))
        print_completed_string(job, step)



@ex
@Project.pre(has_fort_files)
@Project.pre(files_ready)
@Project.pre(preeq_finished)
@Project.post(fort_eqrcut_files_ready)
@Project.operation
def replace_keyword_fort_eqrcut_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")

    prev_name = "preeq"
    name = "eqrcut" #, "eqrcut", "equil", "prod"]
    

    #update the rcut and boxlength
    fort_12 = job.fn(f"fort.12.{prev_name}")
    f = open (fort_12,'r')
    lines = f.readlines()
    f.close()
    total_data = len(lines)
    new_length = float(lines[total_data-1].split()[0])

    del lines, total_data, f
    
    job.sp.BOX2L = new_length

    length2 = job.sp.BOX2L
    rcut2 = round(length2 * 0.40, 1)

    

    variables = [
        length2,
        rcut2,
    ]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    file_name = job.fn(f"fort.4.{name}")
    i = 0
    for i in range(len(variables)):
        with fileinput.FileInput(file_name, inplace=True) as file:
            for line in file:
                print(line.replace(keywords[i], str(variables[i])), end="")


@Project.pre(preeq_finished)
@Project.pre(fort_eqrcut_files_ready)
@Project.post(eqrcut_finished)
@Project.operation(directives={"walltime": 96})
def run_eqrcut(job):
    """Run equilibration to update rcut."""
    from subprocess import PIPE, Popen

    step = "eqrcut"
    """Run the  eqrcut  stage."""
    print_running_string(job, step)
    execommand = mc3s_exec()
    with job:
        shutil.copyfile("fort.4.{}".format(step), "fort.4")
        process = Popen(
            execommand,
            shell=True,
            universal_newlines=True,
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
        )
        output, error = process.communicate()
        print(output)
        shutil.move("fort.12", "fort.12.{}".format(step))
        shutil.move("box1config1a.xyz", "box1config1a.xyz.{}".format(step))
        shutil.move("run1a.dat", "run.{}".format(step))
        shutil.copy("config1a.dat", "fort.77")
        shutil.move("config1a.dat", "config1a.dat.{}".format(step))
        shutil.move("box1movie1a.xyz", "box1movie1a.{}.xyz".format(step))
        shutil.move("box2movie1a.xyz", "box2movie1a.{}.xyz".format(step))
        print_completed_string(job, step)


@ex
@Project.pre(has_fort_files)
@Project.pre(files_ready)
@Project.pre(eqrcut_finished)
@Project.post(fort_equil_files_ready)
@Project.operation
def replace_keyword_fort_equil_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")

    prev_name = "eqrcut"
    name = "equil" #, "eqrcut", "equil", "prod"]
    

    #update the rcut and boxlength
    fort_12 = job.fn(f"fort.12.{prev_name}")
    f = open (fort_12,'r')
    lines = f.readlines()
    f.close()
    total_data = len(lines)
    new_length = float(lines[total_data-1].split()[0])

    del lines, total_data, f
    
    job.sp.BOX2L = new_length

    length2 = job.sp.BOX2L
    rcut2 = round(length2 * 0.40, 1)

    

    variables = [
        length2,
        rcut2,
    ]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    file_name = job.fn(f"fort.4.{name}")
    i = 0
    for i in range(len(variables)):
        with fileinput.FileInput(file_name, inplace=True) as file:
            for line in file:
                print(line.replace(keywords[i], str(variables[i])), end="")


@Project.pre(eqrcut_finished)
@Project.pre(fort_equil_files_ready)
@Project.post(equil_finished)
@Project.post(all_equil_replicates_done)
@Project.operation(directives={"walltime": 96})
def run_equil(job):
    """Run equilibration."""
    from subprocess import PIPE, Popen

    step = "equil" + str(job.doc.equil_replicates_done)
    """Run the  equil  stage."""
    print_running_string(job, step)
    execommand = mc3s_exec()
    with job:
        shutil.copyfile("fort.4.equil", "fort.4")
        process = Popen(
            execommand,
            shell=True,
            universal_newlines=True,
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
        )
        output, error = process.communicate()
        print(output)
        shutil.move("fort.12", "fort.12.{}".format(step))
        shutil.move("box1config1a.xyz", "box1config1a.xyz.{}".format(step))
        shutil.move("run1a.dat", "run.{}".format(step))
        shutil.copy("config1a.dat", "fort.77")
        shutil.move("config1a.dat", "config1a.dat.{}".format(step))
        shutil.move("box1movie1a.xyz", "box1movie1a.{}.xyz".format(step))
        shutil.move("box2movie1a.xyz", "box2movie1a.{}.xyz".format(step))
        job.doc.equil_replicates_done += 1
    print_completed_string(job, step)



@ex
@Project.pre(has_fort_files)
@Project.pre(files_ready)
@Project.pre(all_equil_replicates_done)
@Project.post(fort_prod_files_ready)
@Project.operation
def replace_keyword_fort_prod_gemc(job):
    """Replace keywords with the values of the variables defined in signac statepoint."""
    print("Replacing keywords in fort files.")

    name = "prod" #, "eqrcut", "equil", "prod"]

    length2 = job.sp.BOX2L
    rcut2 = round(length2 * 0.40, 1)

    

    variables = [
        length2,
        rcut2,
    ]
    keywords = [
        "BOX2L",
        "RCUT2",
    ]

    file_name = job.fn(f"fort.4.{name}")
    i = 0
    for i in range(len(variables)):
        with fileinput.FileInput(file_name, inplace=True) as file:
            for line in file:
                print(line.replace(keywords[i], str(variables[i])), end="")



@Project.post(prod_finished)
@Project.post(all_prod_replicates_done)
@Project.pre(all_equil_replicates_done)
@Project.pre(fort_prod_files_ready)
@Project.operation(directives={"walltime": 96})
def run_prod(job):
    """Run production."""
    from subprocess import PIPE, Popen

    replicate = job.doc.prod_replicates_done
    step = "prod" + str(replicate)
    """Run the prod stage."""
    print_running_string(job, step)
    execommand = mc3s_exec()
    with job:
        shutil.copyfile("fort.4.prod", "fort.4")
        process = Popen(
            execommand,
            shell=True,
            universal_newlines=True,
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
        )
        output, error = process.communicate()
        print(output)
        shutil.move("fort.12", "fort.12.{}".format(step))
        shutil.move("box1config1a.xyz", "box1config1a.xyz.{}".format(step))
        shutil.move("run1a.dat", "run.{}".format(step))
        shutil.copy("config1a.dat", "fort.77")
        shutil.move("config1a.dat", "config1a.dat.{}".format(step))
        shutil.move("box1movie1a.xyz", "box1movie1a.{}.xyz".format(step))
        shutil.move("box2movie1a.xyz", "box2movie1a.{}.xyz".format(step))
        shutil.move("movie1a.dat", "movie1a.{}.dat".format(step))

        job.doc.prod_replicates_done += 1
        print_completed_string(job, step)
        if all_prod_replicates_done(job):
            print(
                "All prod replicates done. Simulation finished for {} molecule and {} zeolite , Pressure= {} MPa, Temperature={},  replica = {}.".format(
                    job,
                    job.sp.MOLTYPE,
                    job.sp.ZEO_NAME,
                    job.sp.PRESSURE,
                    job.sp.TEMPERATURE,
                    job.sp.SEED,
                )
            )
            with open("production_information.txt", "w") as text_file:
                prod_file = text_file.write(
                    "All prod replicates done. Simulation finishedfor {} molecule and {} zeolite , Pressure= {} MPa, Temperature={},  replica = {}.".format(
                        job,
                        job.sp.MOLTYPE,
                        job.sp.ZEO_NAME,
                        job.sp.PRESSURE,
                        job.sp.TEMPERATURE,
                        job.sp.SEED,
                    )
                )
            text_file.close()




if __name__ == "__main__":
    pr = Project()
    pr.main()


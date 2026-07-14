# NH3 Unary Workflow

This repository contains a Signac/Signac-Flow workflow for running NH3 adsorption simulations with MCCCS-MN in a staged automated pipeline.

## What This Repository Does

The workflow is designed to be used in two local work directories, `test1/` and `test2/`.

1. Run `init.py` from the repository root to create the Signac project folders.
2. Copy `project.py`, `src/`, and `templates/` into the chosen work directory.
3. Run `python project.py submit` inside that work directory to launch the workflow.

Each copied directory becomes its own Signac project with its own `.signac/` metadata and job workspace.

## Dependencies

Use the provided Conda environment whenever possible:

```bash
conda env create -f environment.yml
conda activate signac25
```

The workflow expects these Python packages to be available:

* `signac`
* `signac-flow`
* `numpy`
* `scipy`
* `pandas`

Those packages are already listed in `environment.yml`.

### MCCCS-MN executable

The simulation stages call the MCCCS-MN `topmon` executable. The path is configured in `project.py` and can also be set with an environment variable:

```bash
export MCCCS_MN_EXECUTABLE=/path/to/MCCCS-MN/src/topmon
```

If the environment variable is not set, the workflow falls back to the current repository default path in `project.py`.

## Repository Layout

The repository root contains:

* `init.py` - initializes the Signac work directories and seeds the state points.
* `project.py` - defines the Signac-Flow operations, labels, and submission logic.
* `src/` - simulation input files copied into each job.
* `templates/` - submission templates used by Signac-Flow.

The copied workflow directory must contain this structure:

```text
test1/
  project.py
  src/
    fort.4.preeq
    fort.4.eqrcut
    fort.4.equil
    fort.4.prod
    topmon.inp
    structures/
      MFI-1.cif
      MFI-1.ztb
  templates/
    script.sh
    msi.sh
    metropolis.sh

```

The `src/structures/` directory is required for zeolite input. The current workflow does not require `input_struc.xyz`.

The repository examples already include the reference zeolite files under `test1/src/structures/`. If you are creating a fresh workflow copy, copy that `structures/` subdirectory as well or replace it with equivalent `.cif` and `.ztb` files for your zeolite.

## Variables You Must Provide

The workflow state points are defined in `init.py`. The user must provide or edit these values for a real run:

* `TEMPERATURE` - the simulation temperature for each state point.
* `PRESSURE` - the simulation pressure for each state point.
* `ZEO_NAME` - the zeolite/material name, which must match files in `src/structures/`.
* `BOX2L` - the vapor-box length guess for each pressure. This should be a reasonable initial estimate for the vapor box length.
* `PMSWAP`, `PMTRA`, `PMROT` - Monte Carlo move probabilities.
* `ZB1` through `ZB5` and `NB6` through `NB8` - the molecule-count slots used by the `fort.4` templates.
* `NSTEPPREEQ`, `NSTEPEQUIL`, `NSTEPPROD` - the number of MC cycles in each stage.

The `fort.4` templates are written to support eight molecule slots at once. In this workflow layout, the last three slots are reserved for `N2`, `H2`, and `NH3` respectively. For a unary simulation, you should set the slot values and Monte Carlo probabilities so that only the target species is active and the swap/translation/rotation probabilities are consistent with that single-component run.

The number of equilibration and production replicas is controlled in `project.py`. Update the values in the `set_equil_replicates` and `set_prod_replicates` operations if you want more or fewer equilibration or production runs.

## Bootstrap Step

From the repository root, initialize the work directories:

```bash
python init.py
```

This creates or refreshes the `test1/` and `test2/` Signac project folders and seeds the job state points used by the workflow.

## Copy the Workflow Files

After running `init.py`, copy the runnable workflow files into the target directory:

```bash
cp project.py test1/
cp -r src templates test1/
```

If you only want to run one case, copy the files into that one directory and work there.

## Required Files in `src/`

The workflow stages expect these files in the copied `src/` directory:

* `fort.4.preeq`
* `fort.4.eqrcut`
* `fort.4.equil`
* `fort.4.prod`
* `topmon.inp`
* `structures/MFI-1.cif`
* `structures/MFI-1.ztb`

The `fort.4.*` files contain placeholder keywords such as `PRESSURE`, `TEMPERATURE`, `BOX2L`, `RCUT1`, `PMSWAP`, and the replica counters. The workflow replaces those placeholders before each stage runs.

## How the Signac Workflow Works

The workflow is controlled by state points created in `init.py`. Each job includes:

* pressure
* temperature
* random seed
* molecule type and 8-slot molecule counts
* zeolite/material name
* molecule counts
* move probabilities
* stage lengths

`project.py` then uses Signac labels to determine which operations are eligible.

The main flow is:

1. Copy the `fort.4.*` inputs into the job workspace.
2. Copy `topmon.inp` into the job workspace.
3. Copy the zeolite structure files from `src/structures/` into the job workspace.
4. Replace the placeholder keywords in the input files with state-point values.
5. Run `preeq`.
6. Read the output box length from `fort.12.preeq` and update `BOX2L`.
7. Run `eqrcut`.
8. Update the `equil` input and run the equilibration stage.
9. Update the `prod` input and run the production stage.

The workflow stores completion state in `job.doc`, including counters such as `equil_replicates_done` and `prod_replicates_done`.

## Running the Automated Workflow

Run the workflow from inside the copied project directory:

```bash
cd test1
export MCCCS_MN_EXECUTABLE=/path/to/MCCCS-MN/src/topmon
python project.py submit
```

`submit` asks Signac-Flow to inspect the current job labels and submit any ready operations to the active execution environment. If you are running on MSI-style Slurm infrastructure, the `msi.sh` template is used automatically when the hostname matches the configured environment class.

Useful follow-up commands:

```bash
python project.py status
python project.py run
```

`status` is the easiest way to see which labels or operations are blocking progress.

## Recommended Order of Use

1. Create the Conda environment.
2. Set `MCCCS_MN_EXECUTABLE` or update the fallback path in `project.py`.
3. Run `python init.py`.
4. Copy `project.py`, `src/`, and `templates/` into `test1/` or `test2/`.
5. Confirm the copied `src/structures/` directory contains the zeolite files.
6. Run `python project.py submit` from inside the chosen work directory.

## Notes

* The workflow depends on the copied `src/` files being present in the job workspace before submission.
* If you change the zeolite name, add matching `.cif` and `.ztb` files under `src/structures/` and update the state point in `init.py`.
* For unary runs, review the move probabilities in `init.py` and make sure the target species occupies the intended molecule slot.
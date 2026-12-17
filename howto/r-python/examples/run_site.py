import os
from pathlib import Path

from lpjguess.output import plot_runner
from lpjguess.runner import *

# Path to the LPJ-GUESS repository.
repo = Path("/path/to/dave")

# guesscmd.exe on windows; guess on other systems
exe = "guesscmd.exe" if os.name == "nt" else "guess"

# Path to the instruction file and output directory.
ins = repo / "benchmarks/ozflux/CumberlandPlain/CumberlandPlain.ins"
runs = Path.home() / "dave-runs" / "python-baseline"

settings = RunSettings.Local(
    str(repo / "build" / exe), # Path to the LPJ-GUESS executable
    str(runs),  # Path to the output directory
    "nc",       # Input module for (always "nc" for DAVE simulations)
    1,          # Maximum number of simultaneous jobs
    "baseline", # Job name
    True,       # Pin processes to specific CPUs
    "fail",     # Fail rather than overwrite existing output files
)

result = run_simulations(
    settings,                     # Run settings for the simulation
    [simulation("baseline", [])], # The simulations to be run
    [str(ins)],                   # The instruction files to run
    [],                           # Can change the enabled PFTs if needed
    ConsoleProgressReporter(),
)

# Print the summary of the simulation results
print(f"{result.SuccessfulJobs}/{result.TotalJobs} jobs succeeded")
if result.Error is not None or result.FailedJobs:
    raise RuntimeError(result.Error)

# Make a simple plot of total daily LAI.
plot_runner(runs, "dlai", columns="Total").show()

import os
from pathlib import Path

from lpjguess.output import plot_runner, read_runner
from lpjguess.runner import *

repo = Path("/path/to/dave")
sites = ["CumberlandPlain"]
out_dir = "/path/to/output"

# Executable is typically guesscmd.exe on windows, and guess on other platforms
exe = "guesscmd.exe" if os.name == "nt" else "guess"

# Generate list of instruction files to run, from the sites specified above
ins = [repo / f"benchmarks/ozflux/{site}/{site}.ins" for site in sites]

settings = RunSettings.Local(
    str(repo / "build" / exe), # Path to executable
    out_dir,                   # Output directory
    "nc",                      # Input module (always "nc" for dave simulations)
    2,                         # Number of CPUs to use
    "sla",                     # Experiment name (descriptive label)
    True,                      # Pin processes to CPUs
    "fail",                    # Fail if output path already contains outputs
)

# Create one simulation foreach SLA value
sla_values = [8, 9.2, 11]
simulations = [
    simulation(f"sla_{sla}", [BlockParameter("pft", "MRS", "sla", sla)])
    for sla in sla_values
]

result = run_simulations(
    settings, simulations, ins, ["MRS"], ConsoleProgressReporter(),
)

print(f"{result.SuccessfulJobs}/{result.TotalJobs} jobs succeeded")
if result.Error is not None or result.FailedJobs:
    raise RuntimeError(result.Error)

p = plot_runner(out_dir, "dlai", columns="Total", colour_by="simulation")
p.show()

lai = read_runner(out_dir, "dlai")
total = lai.loc[lai["variable"] == "Total"]
print(total.groupby("simulation")["value"].mean())

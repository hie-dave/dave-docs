library(lpjguessRunner)
library(lpjguessOutput)

repo <- "/path/to/dave"
exe <- if (.Platform$OS.type == "windows") "guesscmd.exe" else "guess"
ins <- file.path(repo, "benchmarks", "ozflux", "CumberlandPlain",
                 "CumberlandPlain.ins")
runs <- file.path(path.expand("~"), "dave-runs", "r-baseline")

settings <- run_settings_local(
    guess_path = file.path(repo, "build", exe),
    output_directory = runs,
    input_module = "nc",
    cpu_count = 1
)

result <- run_simulations(
    settings = settings,
    simulations = list(simulation("baseline")),
    instruction_files = ins,
    existing_output_policy = "fail"
)
print(result)

p <- plot_runner(runs, "dlai", columns = "Total")
print(p)

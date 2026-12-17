from pathlib import Path

from lpjguess.output import plot_dave, read_dave

repo = Path("/path/to/dave")
site = "CumberlandPlain"

p = plot_dave(repo, "dlai", site, columns="Total")
p.show()

lai = read_dave(repo, "dlai", site)
total = lai.loc[lai["variable"] == "Total"]
print(total[["Date", "value"]].head())

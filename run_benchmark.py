"""Execute the full notebook and publish its measured report locally."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

path = Path("Noise2Self_UNet.ipynb")
nb = nbformat.read(path, as_version=4)
nbformat.validate(nb)
NotebookClient(nb, timeout=7200, kernel_name="python3").execute()
nbformat.write(nb, path)
readme = Path("README.md")
start, end = "<!-- UNET_RESULTS_START -->", "<!-- UNET_RESULTS_END -->"
before, rest = readme.read_text(encoding="utf-8").split(start, 1)
_, after = rest.split(end, 1)
report = Path("results/unet/report.md").read_text(encoding="utf-8")
readme.write_text(before + start + "\n" + report.rstrip() + "\n" + end + after, encoding="utf-8")
print(report)

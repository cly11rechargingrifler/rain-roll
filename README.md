# Rain-induced roll on slotted plates

Companion code and derived data for **Limits of a weighted boundary approximation for roll angular impulse from finite drops on slotted plates**.

The model transfers the normal momentum of intercepted liquid columns at the point of interception. Two plates can share area, second moment of area and weighted boundary integral yet have different spatial integrals of squared angular impulse. At 5 mm drop diameter, the 42 mm plate pair gives a certified lower bound above 5.42% on the worst relative error of a common prediction of that integral. The corresponding numerical error for population roll RMS is about 2.83%.

## Quick check

From the repository root, run with Python 3.10 or later and assertions enabled.

```sh
python3 reproduce.py
```

This uses only the Python standard library. It checks SHA-256 digests, the integer enclosure, 14,700 rectangle overlap cases, Table 2 classifications, regional and daily ratios, slot permutations, date omissions and four transmission crossings. Expected output includes 202 true positives, 32 false positives and no missed cases above 5% among 1,104 numerical cases. The deliberate 1 mm strip example lies outside the theorem.

## Figures and synthetic geometries

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py --figures
python src/screen.py
```

The figures command checks 92 spatial coefficients and redraws all eight figures under results/ from equations and archived data. The optional screen command repeats the refined FFT and line integration for 24 slotted plates and 12 stars at 23 diameters. It allocates large 4096 by 4096 arrays. Run `python src/screen.py gap0` for one geometry. The other 12 reference outlines are represented by numerical results only.

## Replay from original NASA observations

Obtain the nine unmodified tar files in [the archive manifest](data/archives.csv) from NASA GHRC DAAC. The manifest gives dates, exact filenames, dataset DOIs and file hashes. Place the files in raw/ without unpacking. Access may require Earthdata sign-in. Keep credentials outside this repository.

- Iowa, [IFloodS](https://doi.org/10.5067/GPMGV/IFLOODS/2DVD/DATA301)
- North Carolina, [IPHEx](https://doi.org/10.5067/IPHEX/2DVD/DATA301)
- Oklahoma, [MC3E](https://doi.org/10.5067/GPMGV/MC3E/2DVD/DATA301)

With NumPy and a C++17 compiler named c++ on the path, run these commands sequentially. The script builds a local shared library, checks the input hashes and compares the regenerated CSV values against the deposited files. You may substitute another data directory for raw.

```sh
python src/replay.py raw
python src/replay.py raw --mode order
python src/replay.py raw --mode laws
```

Expected counts are 9,024 nominal rows, 9,024 slot-order rows, 24 pooled sensitivity rows and 18 spectra. The minute rows combine two footprint models and two orientations of the same 2,256 selected minutes. Do not treat them as independent observations.

## Scope and provenance

See [the data dictionary](DATA.md) for units, input sources and coverage. Original archives, third-party geometry assets and precompiled binaries are excluded. The raw replay covers the two slotted pairs and their sensitivity tests. Reference-outline transfer and the original 45 comparisons start from derived tables. These simulations have no independent wet-edge force calibration.

Tested on macOS with Python 3.13, NumPy 2.5.3 and Matplotlib 3.11.2. OpenAI Codex assisted with derivations, numerical implementation, plotting scripts and documentation. When citing the observations, credit Petersen and Tokay and the three NASA datasets above.

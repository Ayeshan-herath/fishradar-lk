# FishRadar LK

FishRadar LK is a learning project investigating whether historical fishing catch and effort records, combined with historical ocean conditions, can support useful predictions of potential fishing zones around Sri Lanka.

**Current stage: Milestone 01 - project initialization.** No datasets have been acquired or audited, and no models have been trained. Target species, study area, dates, prediction target and achievable map resolution remain undecided.

## Objectives and approach

- Audit real fishing records before deciding whether supervised learning is feasible.
- Match suitable fishing observations with ocean conditions at compatible places and times.
- Compare models with simple baselines using realistic geographic and time-based validation.
- After evaluation, investigate current ocean inputs, automation and a GPS-enabled application with offline access.

Follow an ML-first, project-based learning approach: learn each tool when a concrete project task needs it. Frontend, backend and deployment work belong to later milestones.

## Development environment

Use **Python 3.11** for this project. The development machine has Python 3.11.8 alongside the default Python 3.14.4. Explicitly select 3.11; other versions have not been tested for this setup.

A virtual environment is a private Python environment for this project. It separates future dependencies from other projects and the system installation. Recreate it on each machine; do not commit it.

From the project root in Windows PowerShell:

```powershell
# Inspect available interpreters.
py -0p
py -3.11 --version

# Run once for a fresh local environment.
py -3.11 -m venv .venv

# Direct invocation works without activation.
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe -m pip install --disable-pip-version-check -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts\check_environment.py
```

Optional activation: `.\.venv\Scripts\Activate.ps1`. If PowerShell blocks it, use the direct interpreter commands above; changing execution policy is unnecessary.

`requirements.txt` intentionally has no third-party packages. Python's standard library is sufficient for this milestone. Add packages when a later task needs them, after checking interpreter compatibility. No ML or geospatial stack is needed yet.

## Folder and file guide

| Path | Purpose |
| --- | --- |
| `data/raw/` | Original fishing source records; preserve them unchanged. |
| `data/external/` | Supporting ocean and geographic source files. |
| `data/interim/` | Temporary cleaning and matching outputs. |
| `data/processed/` | Audited, prepared inputs for later analysis and modeling. |
| `docs/` | Future audit notes, source metadata and project decisions. |
| `notebooks/` | Future exploratory analysis and explanations. |
| `src/fishradar_lk/` | Reusable Python code for future processing and modeling. |
| `src/fishradar_lk/__init__.py` | Marks the package; currently contains only a descriptive docstring. |
| `scripts/check_environment.py` | Checks the interpreter, environment and workspace without data or network access. |
| `models/` | Future saved model artifacts; initially empty. |
| `reports/` | Future analysis and evaluation write-ups. |
| `reports/figures/` | Future plots and evaluation graphics. |
| `.venv/` | Local Python environment; ignored by Git. |
| `.git/` | Existing local Git history and repository settings. |
| `.gitignore` | Excludes environments, generated files, data, models and local secrets. |
| `.gitattributes` | Existing rule preserving PDFs as binary files. |
| `requirements.txt` | Initial dependency declaration; comments only. |
| `README.md` | Objectives, setup, workflow and limitations. |
| `FishRadar_LK_Project_Document.pdf` | Existing project reference document. |
| `.gitkeep` files | Empty placeholders so Git preserves otherwise empty folders. |

Data and model contents are ignored by default. When real data is introduced, keep acquisition instructions, versions, checksums and audit decisions in `docs/`. Do not overwrite raw observations during cleaning. Packaging configuration can be added when reusable code needs it.

## Planned workflow

Only step 1 belongs to the current milestone.

1. **Initialize:** establish Git, Python, an isolated environment, folders and documentation.
2. **Audit candidate data:** inspect permissions, fields, coverage, units, precision, missingness, duplication and reporting biases. Decide whether to proceed, narrow the question or seek better data.
3. **Define the study:** choose species, region, dates, geographic/time units and a defensible target based on the audit.
4. **Prepare inputs:** acquire compatible historical ocean data, apply quality checks and align observations in space and time. Record product versions and transformations.
5. **Explore and model:** understand coverage and bias, establish simple baselines, then train candidate models using defensible observations.
6. **Evaluate:** hold out later periods and/or geographic areas as appropriate. Prevent nearby or repeated observations from leaking across splits. Assess uncertainty and useful performance.
7. **Integrate later:** assess differences between historical and current ocean products, automate predictions and develop the GPS/offline application after evaluation supports doing so.

## Candidate data sources

These are research candidates, not approved training inputs. No downloads or access arrangements are included in this milestone.

| Source | Possible role | Audit concerns |
| --- | --- | --- |
| [Indian Ocean Tuna Commission (IOTC)](https://iotc.org/data-and-statistics) | Historical catch and effort information for tuna and tuna-like fisheries. | Species, gear, effort definitions, reporting quality, aggregation and confidentiality; public data may be too coarse for local prediction. |
| Sri Lankan fisheries institutions or research partners, if access can be arranged | Potential local catch and effort records. | Access and suitability are unconfirmed. Check permission, coordinates, dates, species, gear, catch units and effort. |
| [NOAA OISST](https://www.ncei.noaa.gov/products/optimum-interpolation-sst) | Candidate historical sea surface temperature input: a daily global 0.25-degree analysis blending satellite and in-situ observations. | Resolution versus fishing-record precision, quality information, interpolation effects, coverage and product version. |
| [Copernicus Marine Data Store](https://data.marine.copernicus.eu/products) | Candidate physical and biogeochemical ocean products; investigate temperature, chlorophyll, currents and sea level. | Exact variables, dates, depth, units, resolution, observation/model origin, access terms and availability of comparable current inputs. Product choices remain open. |

## Data audit gate and limitations

Before accepting fishing records as labels, document:

- **Provenance and permission:** provider, license, acquisition date, version, confidentiality and redistribution rights.
- **Coverage:** species, gears, fleet, region, years and whether observations represent intended users.
- **Measurement meaning:** catch weight/count, effort unit and consistency. Catch per unit effort (CPUE) means catch divided by a defined effort measure; calculate it only when catch and effort are compatible and effort is valid and positive.
- **Location and time:** coordinate reference system, positional precision, time zone, date precision and whether positions represent trips or aggregated areas.
- **Quality:** missing values, duplicates, outliers, implausible coordinates, reporting changes and the meaning of zero catch.
- **Sampling bias:** fishers choose where to fish. Recorded catch reflects effort, gear, targeting and reporting as well as fish availability. An unobserved location is not automatically a zero-catch observation.
- **Environmental matching:** overlapping dates/areas, quality flags, cloud-related gaps where applicable, units, grid scales and avoiding information unavailable at prediction time.
- **Feasibility decision:** whether records support the proposed target and evaluation, or better data/a narrower question is needed.

Historical catch is an imperfect proxy for fish abundance. A model could learn fishing behavior or reporting patterns rather than biological productivity. Coarse records cannot justify highly detailed local maps. Environmental products may contain interpolated or modeled values, and ocean conditions change over time.

Predictions would be uncertain research outputs, not guarantees of catch or navigation/safety advice. Offline functionality would display previously downloaded information and would need to show its age. These capabilities are future plans.

## Milestone 01 boundary

This setup creates no fishing datasets, trains no models and implements no frontend, backend or automation. A data audit must precede any training decision.

Suggested commit message:

```text
chore: initialize ML project structure and Python environment setup
```

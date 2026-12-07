# Historical fishing data sources

## Status and scope

Milestone 02 collects and initially inspects the official IOTC catch (CA) and effort (EF) tables **separately**. The revised scope needs no combined CSV. The notebook compares their headers without joining records. Detailed auditing, merge validation and feasibility analysis are deferred.

## Provider, release and access date

- Original provider/curator: **Indian Ocean Tuna Commission (IOTC), IOTC Secretariat**. Reporting parties supply records that the Secretariat consolidates.
- Dataset: geo-referenced catch and effort, release **2026-11-24**, with **1952-2025** advertised in the filename. Actual coverage has not been audited.
- Official landing page: <https://iotc.org/documents/all-ce-files>.
- Direct release ZIP: <https://iotc.org/sites/default/files/documents/2026/11/IOTC-DATASETS-2026-11-24-CE-1952-2025.zip>.
- Reference page: <https://iotc.org/documents/ce-reference>.
- Legacy reference catalogue: <https://data.iotc.org/reference/latest/domain/legacy/>.
- Local inspection and metadata access date: **2026-12-08 (Asia/Colombo)**. The source ZIP was already downloaded; its original download date/process are unknown. This is not a claim that the main ZIP was downloaded on the inspection date.
- The landing page gives availability as 2026-11-24 and metadata production as 2026-11-25. Preserve the dated release because latest-download links can change.

Local original: `data/raw/iotc/IOTC-DATASETS-2026-11-24-CE-1952-2025.zip`.

| Local object | Bytes | SHA-256 |
| --- | ---: | --- |
| Original CE ZIP | 22,029,892 | `98463078a60965454e9013ce5cb31787c9ba11ac8d6ce0e40e1e8a98d9e7ab38` |
| Extracted CA CSV | 496,573,403 | `8a641946757b6abb80d89cfb2b463bd994f6342f6899754b0784bbd5ab875132` |
| Extracted EF CSV | 115,321,287 | `4b8ee52893a79e1bc768a35e8fa7cbb0891d4ec26af0fc467d466969b2927fcb` |

These checksums verify local byte preservation, not provider authentication. No independently published provider checksum was available for comparison.

## Archive layout and extraction

The outer CE ZIP contains `IOTC-DATASETS-2026-11-24-CA-1952-2025.zip` and `IOTC-DATASETS-2026-11-24-EF-1952-2025.zip`. Each nested ZIP contains its correspondingly named CSV. Nested ZIPs are opened in memory and are not separately written to disk.

```text
data/raw/iotc/
|-- IOTC-DATASETS-2026-11-24-CE-1952-2025.zip  # Preserved original
|-- 2026-11-24/
|   |-- IOTC-DATASETS-2026-11-24-CA-1952-2025.csv
|   `-- IOTC-DATASETS-2026-11-24-EF-1952-2025.csv
`-- reference/                             # Official metadata and code lists
```

Extraction copies the CSV bytes exactly. Existing output files must match their corresponding archive member; otherwise the notebook refuses to overwrite them. The original ZIP is checked before and after extraction.

CA reports species-specific retained catches by reporting stratum, with `CATCH_UNIT_CODE` and `CATCH`. EF reports fishing activity by reporting stratum, with `EFFORT_UNIT_CODE` and `EFFORT`. Neither contains both measures. No combined CSV is present; the revised milestone intentionally inspects these two tables without joining them.

## Initial inspection method and measured results

Run `notebooks/01_fishing_data_collection.ipynb` with the project's Python 3.11 environment. It displays archive/local inventories and each table's filename, shape, column names, first five records, parsing types and memory usage.

The verified headers use comma separation and double-quoted fields. Pandas reads UTF-8 with optional BOM in batches of 50,000 rows. All fields explicitly use Python-backed `string` storage. `na_filter=False` preserves literal `NA` and empty text; blank lines are not silently skipped, and malformed lines raise errors. These are read-time representation choices, not cleaning or semantic type validation.

Every parsed record contributes to the row count. Only the first five records of each table are retained for display; chunks are never concatenated into a full in-memory table. Full scans measured the following on 2026-12-08:

| Dataset | Rows | Columns | Chunks | Largest chunk DataFrame bytes | Sum of deep column bytes across chunks |
| --- | ---: | ---: | ---: | ---: | ---: |
| CA: catch | 2,080,216 | 24 | 42 | 77,520,758 | 3,212,950,036 |
| EF: effort | 695,454 | 19 | 14 | 60,369,065 | 835,329,162 |

Memory depends on parsing representation and library versions. The summed deep column byte count is a logical representation measurement across the scan, not simultaneous resident RAM. The largest chunk figure covers its DataFrame, not parser overhead, previews or the entire Python process.

## Shared column names

`Index.intersection(sort=False)` compares header names without merging records. These 16 names occur in both verified headers:

`YEAR`, `QUARTER`, `MONTH_START`, `MONTH_END`, `FISHING_GROUND_CODE`, `FISHING_GROUND`, `FLEET_CODE`, `FLEET`, `FISHERY_TYPE_CODE`, `FISHERY_TYPE`, `FISHERY_GROUP_CODE`, `FISHERY_GROUP`, `FISHERY_CODE`, `FISHERY`, `GEAR_CODE`, `GEAR`.

CA additionally has species/category fields, its catch-school field, catch unit and catch. EF additionally has its school-type field, effort unit and effort. The school fields have different names: `CATCH_SCHOOL_TYPE_CODE` versus `SCHOOL_TYPE_CODE`. No renaming or equivalence is assumed. Shared names do not establish uniqueness, matching coverage or valid join keys.

## Important columns

Definitions use the [current CE metadata](https://iotc.org/documents/all-ce-files), the actual headers and the [official legacy reference catalogue](https://data.iotc.org/reference/latest/domain/legacy/).

| Column(s) | Meaning and initial handling |
| --- | --- |
| `YEAR`, `QUARTER` | Reporting year and quarter; actual labels include `Q4`, while the webpage describes numeric quarters. No recoding is performed. |
| `MONTH_START`, `MONTH_END` | First and last reporting months; an interval may span months. |
| `FISHING_GROUND_CODE`, `FISHING_GROUND` | Spatial stratum identifier and associated label; decoding remains pending. These are not ready-made GPS coordinates. |
| `FLEET_CODE`, `FLEET` | Reporting fleet identifier and name; not evidence that catches occurred in that fleet's national waters. |
| `FISHERY_TYPE_CODE`, `FISHERY_TYPE` | Fishery type identifier and description. |
| `FISHERY_GROUP_CODE`, `FISHERY_GROUP` | Broader fishery grouping. |
| `FISHERY_CODE`, `FISHERY` | Fishery identifier and description. |
| `GEAR_CODE`, `GEAR` | Fishing gear identifier and description. |
| `CATCH_SCHOOL_TYPE_CODE` (CA), `SCHOOL_TYPE_CODE` (EF) | School association category, such as free-swimming or floating-object associated. No matching or renaming is performed. |
| `SPECIES_CATEGORY_CODE`, `SPECIES_CATEGORY` (CA) | Species/taxon grouping. |
| `SPECIES_CODE`, `SPECIES`, `SPECIES_SCIENTIFIC` (CA) | Species identifier, common name and scientific name. |
| `CATCH_UNIT_CODE`, `CATCH` (CA) | Retained catch value and its reporting unit; interpret each row using its unit code. |
| `EFFORT_UNIT_CODE`, `EFFORT` (EF) | Fishing effort value and reporting unit; different units are not interchangeable. |

The official [catch-unit list](https://data.iotc.org/reference/latest/domain/legacy/codelists/LEGACY_CATCH_UNITS.csv) defines `KG` as round weight in kilograms, `MT` as round weight in metric tonnes and `NO` as number of fish. Initial catch rows use `NO`. Do not assume all catches are tonnes.

The official [effort-unit list](https://data.iotc.org/reference/latest/domain/legacy/codelists/LEGACY_EFFORT_UNITS.csv) defines, for example, `HOOKS` as number of hooks, `FDAYS` as fishing days and `SETS` as number of sets. These are examples from the code list, not a claim that all occur in this release. Initial effort rows use `HOOKS`.

The official [school-type list](https://data.iotc.org/reference/latest/domain/legacy/codelists/LEGACY_SCHOOL_TYPES.csv) defines `UNCL` as unknown. No code-to-label mapping or unit conversion is applied to records.

## Reference discrepancies

- The release webpage describes a combined-table structure, but no combined CSV exists in the supplied outer/nested ZIPs. Webpage dimensions are not substituted for local measurements.
- Its blanket tonnes description of `CATCH` conflicts with its mixed-unit description, the actual `NO` records and the official unit list. Follow each row's unit code.
- The linked reference ZIP is `IOTC-DATASETS-2026-02-24-CE-Reference_1950-2024.zip`, predating this release. Its XLSX `NOTES` sheet identifies size-frequency statistics; sheets include `SFSUMTT` and `CodeMeas`. It is preserved as downloaded but not treated as this release's authoritative CE schema.
- Spatial code interpretation and quarter-label differences need later verification. No grid coordinates are invented.

Reference ZIP SHA-256: `300fd4028e4627d9f2eebc898d306d93ffdda41468e3d59005a103143e482837`.

The local `reference/` folder retains that ZIP, snapshots of both source pages and the legacy catalogue HTML, plus the three cited unit/school CSV code lists. They are supporting metadata, excluded from Git alongside raw data.

## Rights, licence requirements and acknowledgement

The [release page](https://iotc.org/documents/all-ce-files) describes these released data as public-domain data requiring source acknowledgement. No separate Creative Commons licence is inferred.

The [reference page](https://iotc.org/documents/ce-reference) explains that public data must prevent identifying individual-vessel catches. Finer time/area data require written source authorization and confidentiality constraints. Do not infer permission to reconstruct confidential vessel records; recheck terms for future releases.

Suggested acknowledgement: **Source: Indian Ocean Tuna Commission (IOTC), IOTC Secretariat, geo-referenced catch and effort release 2026-11-24 (1952-2025); metadata accessed 8 December 2026.** Link the release page in reports and credit IOTC for notebook previews. Distinguish project calculations from provider records.

## Limitations and milestone boundary

Official documentation describes incomplete reporting, records that may represent samples rather than total catches, varying effort units and coarse/irregular spatial aggregation. These are limitations to investigate, not a suitability decision.

Coverage, missingness, duplicates, grid precision, zero interpretation, effort repetition across species and historical reporting changes have not been audited. Fleet identity is not spatial coverage; catch is not direct abundance; unobserved locations are not negative examples. Detailed data auditing, merge validation and feasibility analysis belong to later milestones.

No synthetic records, cleaning, imputation, permanent filtering, joins, CPUE calculations, satellite collection or model training are included. Stop after the separate CA/EF structural inspections and shared-header comparison.

## Git handling

The existing `/data/**/*` rules exclude ZIPs, extracted CSVs and downloaded reference files while keeping `.gitkeep` placeholders. The notebook verifies ignored status and checks that raw datasets are not already tracked. Notebook outputs intentionally retain small first-five-record previews and inspection summaries; bulk source tables remain local.

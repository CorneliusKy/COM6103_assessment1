# Apple device carbon footprints
COM6103 Assessment 1 · Student ID 2303475


```powershell
py -3 analyse.py
py -3 verify.py
```
analyse.py rebuilds the three CSV files under outputs folder.
verify.py checks source tokens, calculations and embedded results.

## Data and evidence
| Location | Contents |
|---|---|
| data/source_cells.csv | Working transcription of the five selected tables on pp. 84–85 of Apple's 2025 Environmental Progress Report. Each line represents a published model row; pipe-separated configuration cells follow the source order. |
| outputs/configurations.csv | One row per reported model and configuration, with the published page, column index, kg CO₂e and before-credit marker. “As listed” identifies the display configuration named by the row. |
| outputs/category_statistics.csv | Four combinations of the first/last source column and inclusion/exclusion of the Mac Pro. Each contains five categories with both measures of centre, counts and ranges. |
| outputs/matched_phones.csv | Eligible within-model pairs for three storage contrasts. Percentage change = 100 × (larger − smaller footprint) / smaller footprint. |
| presentation/ | Editable HTML layout, interactive chart code and reference list. |
| submission_links.txt | Fields for the required module-issued GitHub URL and your video. |

The source table uses storage4 = 128 GB, 256 GB, 512 GB, 1 TB. desktop5 = 256 GB, 512 GB, 1 TB, 4 TB, 8 TB. watch7 = aluminium/Sport Loop, titanium/Sport Loop, aluminium/Milanese Loop, titanium/Milanese Loop, titanium/Alpine Loop, titanium/Trail Loop, titanium/Titanium Milanese Loop. display1 = as listed. Tablet rows all specify Wi-Fi + Cellular. Manufacturer product names have been shortened in the transcription without merging rows.
The numbers are published estimates. Original published reports and publisher artwork are available via the references. This project does not apply an open licence to third-party materials.
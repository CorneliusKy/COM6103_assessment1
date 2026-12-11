# Apple Device Carbon Footprints: A Comparison Across Product Categories and iPhone Storage Options
COM6103 Assessment 1   
Student ID 2303475


### Across the five product categories in Apple’s 2025 Environmental Progress Report, which has the highest typical carbon footprint per device, and how much does the reported footprint change when comparing storage options within the same iPhone model?


```powershell
py -3 analyse.py
py -3 verify.py
```
analyse.py rebuilds the three CSV files under outputs folder.
verify.py checks source tokens, calculations and embedded results.

### Opening the interactive dashboard

Download the HTML dashboard and open it directly in a modern web browser, such as Google Chrome, Microsoft Edge or Safari on a computer.

Moodle’s built-in preview and mobile document viewers may restrict JavaScript, preventing interactive charts and dropdown menus from functioning correctly.

The dashboard is self-contained and does not require Python installation or the execution of analyse.py or verify.py to operate.

## Data and evidence
| Location | Contents |
|---|---|
| data/source_cells.csv | Working transcription of the five selected tables on pp. 84–85 of Apple's 2025 Environmental Progress Report. Each line represents a published model row; pipe-separated configuration cells follow the source order. |
| outputs/configurations.csv | One row per reported model and configuration, with the published page, column index, kg CO₂e and before-credit marker. “As listed” identifies the display configuration named by the row. |
| outputs/category_statistics.csv | Four combinations of the first/last source column and inclusion/exclusion of the Mac Pro. Each contains five categories with both measures of centre, counts and ranges. |
| outputs/matched_phones.csv | Eligible within-model pairs for three storage contrasts. Percentage change = 100 × (larger − smaller footprint) / smaller footprint. |
| presentation/ | Editable HTML layout, interactive chart code and reference list. |
| submission_links.txt | Fields for the GitHub URL and video presentation. |

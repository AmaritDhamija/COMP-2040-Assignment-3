# Opioid incidents and naloxone in Winnipeg

In Assignment 2, I found that Winnipeg paramedics recorded 4,786 substance use incidents in 2011 and 9,305 in 2025. I wanted to see how much of that change involved opioids and whether naloxone use followed the same pattern. For January to November, opioid incidents rose by 85.2% from 2025 to 2026 and naloxone doses rose by 74.4%.

## My questions

1. When did Winnipeg record the most opioid incidents?
2. Did opioids make up a larger share of all substance use incidents?
3. Did naloxone doses rise as quickly as opioid incidents?

## Data

I started with the two files from class. Report A was my Assignment 2 dataset. I added Report B for the third question because Report A doesn't say how many doses were given. The course files came without the original download dates.

- [Substance Use](https://data.winnipeg.ca/Fire-and-Paramedic-Service/Substance-Use/6x82-bz5y) records one substance reported by one patient in an incident. I counted each incident once per year, even if it appeared on several rows.
- [Naloxone Administrations](https://data.winnipeg.ca/Fire-and-Paramedic-Service/Naloxone-Administrations/qd6b-q49i) has one row per patient in an incident. I added the doses because a patient can receive more than one.

I joined the totals by year. That lets me compare trends, but I can't tell which individual incidents involved naloxone.

I downloaded both City files on December 11, 2026. The last dispatch date in each was December 10, so I compared January to November in both years. My first comparison ended in September. At that point opioid incidents had just over doubled. With October and November included, the increase came down to 85.2%.

## Running the notebooks

From the project folder, run these commands with Python 3.11 or 3.12.

```text
python -m pip install "pandas>=2,<3" "matplotlib>=3.7,<4" jupyterlab
python -m jupyter lab
```

Open the notebooks in the notebooks folder. Use Restart Kernel and Run All Cells for each one in this order.

1. 01-explore.ipynb checks the original files for repeated records and missing months.
2. 02-clean.ipynb saves the full years and the shorter comparisons in data/clean/.
3. 03-story.ipynb shows the key numbers and charts.

## Adding new data

Download both full CSVs from the links above on the same day. Keep the old files in data/raw/ and save the new ones there as Substance_Use_YYYY-MM-DD.csv and Naloxone_Administrations_YYYY-MM-DD.csv. Use the download date for both names.

In the first code cell of 02-clean.ipynb, change RELEASE from "2026-12-11" to the new date in quotes. The City files include older records, so the notebook reads one pair at a time. Run the notebooks again and check that both years cover the same months. Save and commit the rerun before updating the story.

## Functions in notebooks/year_helpers.py

| Function | Why I use it |
| --- | --- |
| `repeat_count` | Check if a proposed key repeats. |
| `annual_incidents` | Count distinct incidents per year using the approach from Assignment 2. |
| `read_city_file` | Standardize City headers and read each dispatch date format. |
| `compare_keys` | See how much the two releases overlap. |
| `comparison_window` | Find the common cutoff and select matching months. |
| `check_months` | Stop if a year or expected month is missing. |
| `annual_table` | Count incidents, sum doses and check the join. |
| `save_checked` | Reload each saved file and verify its contents. |
| `percent_change` | Compare growth relative to each measure's own starting count. |
| `plot_years` | Keep the two annual charts consistent. |

## Peer Review

I reviewed Tioluwani's Toronto Auto Thefts project. I cloned the repository and ran the exploration notebook successfully. I suggested using min() and max() to correctly identify the earliest and latest dates in the dataset.

[My peer review issue](https://github.com/Tioluwanisodipo/COMP-2040-ASSIGNMENT-3-TIOLUWANI/issues/1)
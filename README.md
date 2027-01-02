# SEC filing counts by year, 2021 to 2026

How many times a year do companies report a new auditor, withdraw their financial statements or file late? This table counts the SEC filings for each year since 2021.

**Full tables and method:** [SEC filing statistics by year](https://clearcapresearch.com/sec-filing-statistics)

| Column | What it counts |
|---|---|
| `auditor_change_8k_4_01` | Form 8-K, Item 4.01: change of auditor |
| `non_reliance_8k_4_02` | Form 8-K, Item 4.02: earlier financial statements can no longer be relied on |
| `late_annual_nt_10k` | Form NT 10-K: late notice for an annual report |
| `late_quarterly_nt_10q` | Form NT 10-Q: late notice for a quarterly report |
| `bankruptcy_8k_1_03` | Form 8-K, Item 1.03: bankruptcy or receivership |
| `cyber_incident_8k_1_05` | Form 8-K, Item 1.05: material cybersecurity incident (in use since December 2023) |
| `restructuring_8k_2_05` | Form 8-K, Item 2.05: exit or disposal costs |
| `directors_officers_8k_5_02` | Form 8-K, Item 5.02: director and top officer changes |

## How it was counted

- Filings, not companies. A filing made jointly by several companies counts once.
- Original filings only, without amendments.
- The year is the filing date. **2026 runs to December 11**, so do not compare it with a full year.
- An 8-K that reports several items counts once under each.
- Totals for Forms 8-K, NT 10-K and NT 10-Q match the SEC's own filing index for 2021 to 2024.

## Count one company yourself

`count_items.py` counts any 8-K item for one company, by year, from the SEC's free data. Put your own name and email in `HEADERS`, then run:

```
python count_items.py 1234567 5.02
```

The first number is the company's CIK, the second is the item. There is a [walkthrough on DEV](https://dev.to/clearcapresearch/count-any-8-k-event-for-any-company-with-30-lines-of-python-and-free-sec-data-27gi).

## Also here: OSHA inspections by year

`osha-inspections-by-year.csv` counts the workplace inspections opened each year since 2021, how many have a citation on file, how many have a serious, repeat or willful one, and the severe injury reports sent to federal OSHA. An inspection can be in more than one citation column. **2026 runs to December 16**, and citations for it are still being issued.

**Full tables and method:** [OSHA inspection statistics by year](https://clearcapresearch.com/osha-inspection-statistics)

There is a [walkthrough on DEV](https://dev.to/clearcapresearch/check-a-company-name-against-the-us-sanctions-lists-with-python-431o) for checking a company name against the US sanctions lists, and a [table of 25 companies checked](https://clearcapresearch.com/sanctions-list-check-by-company).

## Reuse

You may reuse these tables with a link to the page each one comes from.

Sources: SEC EDGAR and US Department of Labor (OSHA), counted by [ClearCap Research](https://clearcapresearch.com). Facts, not advice.


## More free records, same idea

**Workplace safety:** [how to look up a company's OSHA record](https://clearcapresearch.com/guide-osha-records)

**Environment:** [how to look up a company's EPA record](https://clearcapresearch.com/guide-epa-records), with a [Python walkthrough on DEV](https://dev.to/clearcapresearch/look-up-a-companys-epa-inspections-with-python-and-the-free-echo-api-3e9b)

**Recalls:** [FDA recalls by company since 2021](https://clearcapresearch.com/fda-recalls-by-company)

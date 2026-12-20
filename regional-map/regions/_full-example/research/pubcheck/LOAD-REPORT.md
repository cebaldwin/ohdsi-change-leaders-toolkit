# Loading the checked papers

8 candidates checked in 2 batch file(s); 5 papers in publications.json (2 with data used, 3 with authors only); 3 left out (EXCLUDED.md).

## Databases to consider adding to the map

These databases were used as a data source by an included paper but are not on the map. A paper that used one of them counts for the map only through its authors. Add a database node (data.json `databases`) and a pattern in research/patterns.json `dbs`, or note why not.

| Database | Kind | Papers |
|---|---|---|
| European Example Rare Disease Registry | network or European database | c0003 (2026) |

## Read in the abstract only: recheck

Decided from the abstract alone. Read the full text (paper_text.py, then the publisher's page) and record the result in a new batch file; the abstract can miss a national database named in the methods.

- c0004 (2023): An invented primary care data quality study in OMOP

## Organisation names that matched nothing on the map

- Example Private Clinic (c0008)

Add a pattern in research/patterns.json `orgs` for any that is on the map under another name.

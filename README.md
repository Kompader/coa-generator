# CoA Generator

Generate a clearly marked educational Certificate of Analysis from fictional SQLite records. The key SQL technique is a LEFT JOIN starting from the expected tests, so missing results remain visible and block output.

## Run
Python 3.10+. Install ReportLab in a virtual environment.
```bash
python -m pip install -r requirements.txt
python generate.py B-DEMO-001
python -m unittest -v
```
Open demo_coa.pdf.

Try the blocked examples:
```bash
python generate.py B-DEMO-002
python generate.py B-DEMO-003
```
The first contains an OOS result; the second has missing tests. Both exit without producing a new certificate.

## Technical design
- SQLite product, batch, test and result tables.
- SQL LEFT JOIN, parameterised queries and business logic gates.
- PDF output using ReportLab.

## Your independent extension
Add an explicit reporting specification version to the schema and PDF, with a test verifying the displayed version. Or introduce separate samples within each batch and check every required sample/test pair using SQL.

educational starter code, fictional data. Not a real GMP system, validated CoA or batch release authorisation. The simplified demo uses one expected record per batch/test; real systems require controlled sampling plans, versioned specifications, authorised decisions, signatures and formal validation.

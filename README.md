\# Secure Data Import \& Quality Checker



\## Project Overview

This project demonstrates a workflow for securely importing patient data, performing data quality checks, and generating reports. It simulates a real-world \*\*Technical Analyst\*\* task.



\## Features

1\. Securely imports and encrypts sensitive data (`PatientID`).

2\. Performs data quality checks:

&nbsp;  - Missing values

&nbsp;  - Duplicate rows

&nbsp;  - Invalid ages

&nbsp;  - Invalid emails

3\. Generates CSV and Excel reports in the `reports/` folder.

4\. Optional visualization of missing values using charts.



\## Folder Structure

* SecureDataProject/

&nbsp;	- data/

&nbsp;		- raw/

&nbsp;		- processed/

&nbsp;	-reports/

&nbsp;	- src/

&nbsp;		-import\_Data.py

&nbsp;	-main.py

&nbsp;	-README.md

&nbsp;	-requirements.txt

\##How to Run



\## How to Run

1\. Install dependencies:

```bash

pip install -r requirements.txt

2\. Run the project:

python main.py




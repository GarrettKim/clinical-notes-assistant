# Clinical Notes Assistant

A local LLM that answers questions about a patient's hospital stay from MIMIC-IV discharge notes, cites the note text it used, and is scored automatically against MIMIC's structured tables (diagnosis codes, medications).

**Status:** early. The open MIMIC-IV demo data is loaded into PostgreSQL. Search over notes, question answering with citations, and evaluation come next.

## Data rule

Credentialed MIMIC-IV data never goes to a cloud AI service (chat assistants, coding assistants, or any online LLM API). Only models running locally on this machine see real records. Code, error messages and descriptions of results can be shared; query results, note text and patient rows cannot. This follows the PhysioNet Data Use Agreement and its [guidance on using LLMs with credentialed data](https://physionet.org/news/post/llm-responsible-use/).

The open [MIMIC-IV demo](https://physionet.org/content/mimic-iv-demo/2.2/) (100 patients) is exempt. No MIMIC data, demo or full, is committed to this repository.

## Setup

Tested on Ubuntu 24.04 with PostgreSQL.

1. Download the MIMIC-IV demo (v2.2) from PhysioNet into `~/data/mimic-iv-demo`, outside this repo:

   ```bash
   mkdir -p ~/data/mimic-iv-demo
   cd ~/data/mimic-iv-demo
   wget -r -N -c -np -nH --cut-dirs=3 https://physionet.org/files/mimic-iv-demo/2.2/
   ```

2. Get the official loading scripts from [mimic-code](https://github.com/MIT-LCP/mimic-code) and work from inside that folder:

   ```bash
   cd ~
   git clone https://github.com/MIT-LCP/mimic-code.git
   cd mimic-code
   ```

3. Create the database and load the data:

   ```bash
   createdb mimic
   psql -d mimic -f mimic-iv/buildmimic/postgres/create.sql
   psql -d mimic -v ON_ERROR_STOP=1 -v mimic_data_dir=$HOME/data/mimic-iv-demo -f mimic-iv/buildmimic/postgres/load_gz.sql
   psql -d mimic -v ON_ERROR_STOP=1 -v mimic_data_dir=$HOME/data/mimic-iv-demo -f mimic-iv/buildmimic/postgres/constraint.sql
   psql -d mimic -v ON_ERROR_STOP=1 -v mimic_data_dir=$HOME/data/mimic-iv-demo -f mimic-iv/buildmimic/postgres/index.sql
   ```

4. Check the load:

   ```bash
   psql -d mimic -c "SELECT count(*) FROM mimiciv_hosp.patients;"
   ```

   This should return 100.

Note: the demo has no discharge notes (those are in the separately credentialed MIMIC-IV-Note dataset), so early work on note search uses synthetic notes.

## Hardware

Runs fully local: Ryzen 7 9800X3D, Radeon AI PRO R9700 (32 GB) with ROCm, 64 GB RAM.

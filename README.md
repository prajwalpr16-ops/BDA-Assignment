# BDA Assignment — All Five Modules

This repository contains the practical programs and case-study documentation for all five Big Data Analytics modules.

## Repository structure
- `Module-01_Big-Data-Fundamentals/` — CSV/JSON/TXT classification and MySQL vs MongoDB.
- `Module-02_Hadoop-MapReduce/` — HDFS file lifecycle, hashtag MapReduce, Telecom CDR case study.
- `Module-03_MongoDB/` — Library CRUD, student performance, e-commerce/IoT/ACID case studies.
- `Module-04_Hive-Pig/` — Hive employee salary, Pig sales ETL, clickstream and retail warehouse case studies.
- `Module-05_Apache-Spark/` — Spark movie reviews, website popularity, fraud streaming and PageRank/TF-IDF case studies.

## How to upload to the existing GitHub repository
1. Download and extract `BDA_All_Five_Module_Folders.zip`.
2. Open the extracted folder and confirm the five `Module-` directories are directly visible.
3. Open your existing GitHub repository `bda_assignment_usn_184`.
4. Select **Add file → Upload files**.
5. Drag the five module folders into the upload area (or upload their contents using GitHub Desktop).
6. Add a commit message such as `Add all five BDA modules`.
7. Select **Commit changes**.

If GitHub's browser upload does not preserve folder drag-and-drop on your browser, use GitHub Desktop: clone the existing repository, copy the five module folders into the cloned repository, commit and push.

## Important data and execution notes
- The `input/` folders contain compact assignment-aligned sample inputs where supplied. They are not substitutes for every external dataset you downloaded.
- The large external datasets (Amazon Fashion JSON, Online Retail workbook, credit-card fraud CSV, smart-factory CSV, telecom workbook and other Kaggle/UCI files) are intentionally not embedded in this small starter package. Add them under a top-level `datasets/` folder only after checking licenses and GitHub size limits.
- GitHub blocks individual files larger than 100 MB. For large datasets, include a `DATASET_SOURCES.md` with original download URLs and instructions instead of committing the raw file.
- `output/expected_output.txt` files show reference/expected results. They are not proof that the current copy has been freshly executed. Add your own logs and screenshots after running.
- Case studies are labelled honestly as design/reference blueprints when complete end-to-end execution has not been verified. Update their status only after successful execution and evidence are saved.
- Do not upload API keys, passwords, private student data or personal information.

## Environment versions used/recorded
- Module 2: user's verified Hadoop setup was Hadoop 3.3.6 with Java 8/11 on Ubuntu WSL2; assignment lists Hadoop 3.4.3.
- Module 4: user's verified setup was Hive 4.0.1, Pig 0.17.0, Hadoop 3.3.6 and Java 8 on Ubuntu WSL2.
- Module 5: Google Colab, Python 3.13 and PySpark 4.0.5.

## Case-study status
The case-study descriptions, architecture and pseudocode are included. Some are not yet full end-to-end implementations. Refer to each module's case-study README and preserve the distinction between documented, implemented and executed.

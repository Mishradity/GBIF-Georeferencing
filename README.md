| Step Number | Step Name | Step .py File | Person Assigned | Components | Locality String Example | Package Dependencies |
|-------------|-----------|----------------|------------------|------------|---------|------------------------|
| 1 | Data Import | clean.py | Alex |  | Mnt. Robson in BC, Canada. |  |
| 2 | Data Cleaning | clean.py | Alex |  | mnt robson in bc, canada |  |
| 3 | Save to .csv | clean.py | Alex |  | mnt robson in bc, canada |  |
| 4 | Text Parsing | parsing.py | JayJay |  | mnt robson bc canada |  |
| 5 | GADM Level Check | gadm_check.py |  |  | mnt robson bc canada |  |
| 6 | String Matching | string_matching.py | Vicky |  | mnt robson bc canada |  |
| 7 | Geoparsing | geoparsing.py | J + K |  | < mnt robson > < bc > < canada > |  |
| 8 | Dispatch to LLM | llm.py | J + K |  |  |  |


**Steps 3 - 8:**

Use the following configuration:


    import pandas as pd

    df = pd.read_csv('cleaned_data.csv', lowmemory=False)



Use columns: 

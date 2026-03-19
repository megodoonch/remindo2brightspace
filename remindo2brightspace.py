"""
Probably very inefficiently merges downloaded spreadsheets from Remindo and Brightspace for upload to Brightspace.
"""

import pandas as pd

# got by downloading from Remindo (where? no idea) and saving as tab-separated CSV
remindo = "~/Documents/UU_teaching/student-data/M4LP/2026/midterm.csv"
marks = pd.read_csv(remindo, sep="\t")
# run to get the relevant column numbers from Remindo
# for i, column in enumerate(marks.columns):
#     print(i, column)

# Got by exporting grades as CSV from Brightspace only for this item
brightspace = "~/Documents/UU_teaching/student-data/M4LP/2026/brightspace.csv"
template = pd.read_csv(brightspace)
# run to get the column name
# for i, column in enumerate(template.columns):
#     print(i, column)

outpath = "~/Documents/UU_teaching/student-data/M4LP/2026/midterm_grades.csv"

# update me (see above)
column_name = "Midterm Points Grade <Numeric MaxPoints:10>"

# These might be variable
remindo_mark_column = 41
remindo_id_column = 7

# We'll fill this
merged = pd.DataFrame(template)

for i, row in marks.iterrows():
    # Loop to find the matching one
    # This has to be easier in Pandas!
    for _, brightspace_row in template.iterrows():
        # print(brightspace_row[0])
        # Brightspace CSV ids have # in front so use [1:]
        if row[remindo_id_column] == brightspace_row[0][1:]:
            # print(row[7])
            merged[column_name][i] = (row[remindo_mark_column])
            break

# for i, row in merged.iterrows():
#     print(row)

# turn NaN empty slots to 0, don't add an index column
merged.to_csv(outpath, na_rep="0", index=False)
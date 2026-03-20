import os

from pandas import read_csv

my_dir = "/home/meaghan/Documents/UU_teaching/student-data/digital_tools/2026"
csv_file = f"{my_dir}/HW_grading.csv"

just_these_ones = []
###

# comment_subdir = "comments"
# outpath = f"{my_dir}/{comment_subdir}"
outpath = f"{my_dir}/comments.txt"
# os.makedirs(outpath, exist_ok=True)

not_these_ones = ["Group   comments", "Group example", "Group  5 comments", "Group   points", "Group example", "Group  5 points"]

def use_this_column(column_header):
    if just_these_ones:
        do = column_header in just_these_ones
        if do:
            print("Just doing", column_header)
        return do
    else:
        return column_header.lower().startswith("group") and column_header.lower().endswith("comments") and not column_header.lower().endswith("hidden comments") and column_header not in not_these_ones

def use_these_points(column_header):
    return column_header.lower().endswith("points") and column_header.lower().startswith("group") and column_header not in not_these_ones

output_string = ""

with open(csv_file, "r") as f:
    all_marks = read_csv(f, delimiter="\t")
    for c in all_marks.columns:
        if use_these_points(c):
            print(c)
            output_string += f"\n***************\n{c[:-7]}\n{all_marks[c][0]}\n"
        if use_this_column(c):
            print(c)
            comments = ""
            for row in all_marks[c]:
                if str(row) != "nan":
                    try:
                        int(row)
                        comments += f"\nQ{row}\n"
                    except ValueError:
                        if row.startswith("Report"):
                            comments += "\n"
                        comments += f"{row}\n"
            print(comments)
            output_string+=comments

#print(output_string)

with open(f'{outpath}', 'w') as f:
    f.write(output_string)


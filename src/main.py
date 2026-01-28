from io_utils import *
from validation import normalice_column_name, validate_row
from reporting import build_summary, top_errors
import json



if __name__ == "__main__":

    input_file_path = input("Enter the path to the input file: ")
    df = load_file(input_file_path)
    df = normalice_column_name(df)
    print(df.columns)

    clean_rows = []
    error_rows = []
    for row in df.itertuples():
        is_valid, errors, clean_row = validate_row(row._asdict())
        if is_valid:
            clean_rows.append(clean_row)
        else:
            dict_error_row = row._asdict()
            del dict_error_row['Index']
            error_rows.append({"row_number": row.Index + 1, **dict_error_row, "error_code": '|'.join(errors)})

    df_ok = pd.DataFrame(clean_rows)
    df_errors = pd.DataFrame(error_rows, index=None)
    print(df_ok.head(5))
    print(df_errors.head(5))

    save_clean_excel(df_ok, "output/cleaned_data.xlsx")
    save_error_csv(df_errors, "output/error_data.csv")
    
    summary = build_summary(df_ok, df_errors)
    json_summary = json.dumps(summary, indent=4)
    with open("output/summary_report.json", "w") as f:
        f.write(json_summary)


    
import pandas as pd
from pandas.api.types import is_numeric_dtype


def create_Pclass_cols(df: pd.DataFrame) -> pd.DataFrame:
    class_col_name = "Pclass"
    if class_col_name in df.columns:
        df["is_upper_class"] = (df[class_col_name] == 1).astype(int)
        df["is_middle_class"] = (df[class_col_name] == 2).astype(int)
        df["is_lower_class"] = (df[class_col_name] == 3).astype(int)
        df.drop(columns=[class_col_name], inplace=True)
    return df


def create_sex_cols(df: pd.DataFrame):
    sex_col_name = "Sex"
    if sex_col_name in df.columns:
        df["male"] = df[sex_col_name].apply(lambda x: 1 if x == "male" else 0)

        df.drop(columns=[sex_col_name], inplace=True)

    return df


def print_numeric_cols(df: pd.DataFrame):
    numeric_cols = []
    non_numeric_cols = []

    for col in df.columns:
        if is_numeric_dtype(df[col]):
            numeric_cols.append(col)
        else:
            non_numeric_cols.append(col)

    print("Numeric columns:")
    print(numeric_cols)
    print()
    print("Non-numeric columns:")
    print(non_numeric_cols)
    print()

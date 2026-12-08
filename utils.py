import pandas as pd


def load_dataset(uploaded_file):

    uploaded_file.seek(0)

    try:

        df = pd.read_csv(uploaded_file)

    except UnicodeDecodeError:

        uploaded_file.seek(0)

        df = pd.read_csv(
            uploaded_file,
            encoding="latin1"
        )

    if df.empty:

        raise ValueError("The dataset is empty.")

    df.columns = df.columns.astype(str).str.strip()

    if df.columns.duplicated().any():

        raise ValueError(
            "Dataset contains duplicate column names."
        )

    return df


def get_column_types(df):

    return {

        "numerical": df.select_dtypes(
            include="number"
        ).columns.tolist(),

        "categorical": df.select_dtypes(
            include=["object", "category", "string"]
        ).columns.tolist(),

        "datetime": df.select_dtypes(
            include=["datetime"]
        ).columns.tolist()

    }


def dataframe_to_csv(df):

    return df.to_csv(
        index=False
    ).encode("utf-8-sig")


def clean_dataset(df):

    cleaned = df.copy()

    cleaned = cleaned.drop_duplicates()

    cleaned = cleaned.dropna(how="all")

    return cleaned.reset_index(drop=True)
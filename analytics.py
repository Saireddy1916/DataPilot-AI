import json
import pandas as pd
import numpy as np
import duckdb

from utils import get_column_types


# ==========================================
# DATASET OVERVIEW
# ==========================================

def dataset_overview(df):

    return {

        "total_rows": int(df.shape[0]),

        "total_columns": int(df.shape[1]),

        "missing_values": int(
            df.isnull().sum().sum()
        ),

        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        "memory_usage_kb": round(
            df.memory_usage(deep=True).sum() / 1024,
            2
        ),

        "column_types": get_column_types(df)

    }


# ==========================================
# DATA QUALITY ANALYSIS
# ==========================================

def data_quality_report(df):

    rows = []

    for column in df.columns:

        missing = int(df[column].isna().sum())

        rows.append({

            "Column": column,

            "Data Type": str(
                df[column].dtype
            ),

            "Missing Values": missing,

            "Missing Percentage": round(
                missing / len(df) * 100,
                2
            ) if len(df) else 0,

            "Unique Values": int(
                df[column].nunique()
            )

        })

    return pd.DataFrame(rows)


# ==========================================
# STATISTICAL ANALYSIS
# ==========================================

def statistical_summary(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.empty:

        return pd.DataFrame()

    return numeric_df.describe().transpose()


# ==========================================
# CORRELATION ANALYSIS
# ==========================================

def correlation_analysis(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:

        return pd.DataFrame()

    return numeric_df.corr()


# ==========================================
# DATASET PROFILE FOR AI
# ==========================================

def generate_dataset_profile(df):

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    profile = {

        "rows": int(len(df)),

        "columns": df.columns.tolist(),

        "data_types": {

            str(column): str(dtype)

            for column, dtype in df.dtypes.items()

        },

        "missing_values": {

            str(column): int(value)

            for column, value
            in df.isna().sum().items()

        },

        "numeric_statistics": {},

        "categorical_statistics": {}

    }

    for column in numeric_columns:

        series = df[column].replace(
            [np.inf, -np.inf],
            np.nan
        ).dropna()

        if not series.empty:

            profile["numeric_statistics"][column] = {

                "minimum": float(series.min()),

                "maximum": float(series.max()),

                "mean": float(series.mean()),

                "median": float(series.median()),

                "sum": float(series.sum())

            }

    for column in df.select_dtypes(
        include=["object", "category", "string"]
    ).columns:

        profile["categorical_statistics"][column] = {

            "unique_values": int(
                df[column].nunique()
            )

        }

    return profile


# ==========================================
# CONTROLLED ANALYTICS ENGINE
# ==========================================

def execute_analysis(
    df,
    operation,
    column=None,
    group_by=None,
    limit=10
):

    allowed_operations = {

        "sum",
        "mean",
        "median",
        "count",
        "min",
        "max",
        "group_sum",
        "group_mean",
        "value_counts",
        "top_values",
        "missing_values",
        "correlation"

    }

    if operation not in allowed_operations:

        raise ValueError(
            "Unsupported analytical operation."
        )

    if column and column not in df.columns:

        raise ValueError(
            f"Column not found: {column}"
        )

    if group_by and group_by not in df.columns:

        raise ValueError(
            f"Group column not found: {group_by}"
        )

    limit = max(1, min(int(limit), 100))

    if operation == "missing_values":

        return {

            "operation": operation,

            "result": df.isna().sum().to_dict()

        }

    if operation == "correlation":

        return {

            "operation": operation,

            "result": correlation_analysis(
                df
            ).to_dict()

        }

    if operation == "count" and not column:

        return {

            "operation": operation,

            "result": int(len(df))

        }

    if not column:

        raise ValueError(
            "Select a column for this operation."
        )

    series = df[column]

    numeric_operations = {

        "sum", "mean", "median",
        "min", "max", "group_sum",
        "group_mean", "top_values"

    }

    if operation in numeric_operations:

        if not pd.api.types.is_numeric_dtype(series):

            raise ValueError(
                "This operation requires a numerical column."
            )

        series = series.replace(
            [np.inf, -np.inf],
            np.nan
        ).dropna()

        if series.empty:

            raise ValueError(
                "No valid numerical values found."
            )

    if operation == "sum":

        result = float(series.sum())

    elif operation == "mean":

        result = float(series.mean())

    elif operation == "median":

        result = float(series.median())

    elif operation == "count":

        result = int(series.count())

    elif operation == "min":

        result = float(series.min())

    elif operation == "max":

        result = float(series.max())

    elif operation == "value_counts":

        result = series.value_counts().head(
            limit
        ).to_dict()

    elif operation == "top_values":

        result = series.nlargest(
            limit
        ).tolist()

    elif operation in ["group_sum", "group_mean"]:

        if not group_by:

            raise ValueError(
                "Select a grouping column."
            )

        valid_df = df.loc[series.index]

        grouped = valid_df.groupby(
            group_by
        )[column]

        if operation == "group_sum":

            result = grouped.sum(
                min_count=1
            )

        else:

            result = grouped.mean()

        result = result.sort_values(
            ascending=False
        ).head(limit).to_dict()

    return {

        "operation": operation,

        "column": column,

        "group_by": group_by,

        "result": result

    }


# ==========================================
# DUCKDB ANALYTICS
# ==========================================

def duckdb_overview(df):

    connection = duckdb.connect(
        database=":memory:",
        config={
            "enable_external_access": "false"
        }
    )

    try:

        connection.register("dataset", df)

        result = connection.execute(
            """
            SELECT COUNT(*) AS total_records
            FROM dataset
            """
        ).fetchdf()

        return result

    finally:

        connection.close()


# ==========================================
# ENGINE TEST
# ==========================================

if __name__ == "__main__":

    print("\nDataPilot AI - Analytics Engine Test\n")

    df = pd.DataFrame({

        "Product": [
            "Laptop",
            "Phone",
            "Tablet",
            "Laptop",
            "Phone"
        ],

        "Region": [
            "Hyderabad",
            "Bengaluru",
            "Chennai",
            "Hyderabad",
            "Bengaluru"
        ],

        "Revenue": [
            50000,
            25000,
            15000,
            60000,
            30000
        ],

        "Quantity": [
            2, 5, 3, 4, 6
        ]

    })

    print("Dataset Overview:")

    print(
        json.dumps(
            dataset_overview(df),
            indent=4
        )
    )

    print("\nTotal Revenue:")

    print(
        execute_analysis(
            df,
            operation="sum",
            column="Revenue"
        )
    )

    print("\nRevenue by Product:")

    print(
        execute_analysis(
            df,
            operation="group_sum",
            column="Revenue",
            group_by="Product"
        )
    )

    print("\nData Quality Report:")

    print(data_quality_report(df))

    print("\nDuckDB Analysis:")

    print(duckdb_overview(df))

    print("\nDataPilot AI Analytics Engine Working!")
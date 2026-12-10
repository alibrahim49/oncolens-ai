from src.data_loader import load_data, RAW_DATA_PATH
import numpy as np
from src.data_loader import BASE_FEATURES
from src.data_validation import (
    validate_shape,
    validate_columns,
    validate_target,
    calculate_file_hash,
)


def main():

    df = load_data()

    validate_shape(df)
    validate_columns(df)
    validate_target(df)
    
    print("\n--- Data Understanding ---")

    print("Number of samples:", df.shape[0])
    print("Number of columns:", df.shape[1])
    print("Number of values:", df.size)
    
    print("\n--- Missing Values ---")

    missing_values = df.isna().sum()

    print(missing_values)

    print("Total missing values:", missing_values.sum())
    
    print("\n--- Data Types ---")
    print(df.dtypes)

    file_hash = calculate_file_hash(RAW_DATA_PATH)

    print("Dataset validation passed.")
    print("Dataset shape:", df.shape)
    print("SHA-256:", file_hash)
    
    
    print("\n--- Duplicate Values ---")

    duplicate_rows = df.duplicated().sum()

    duplicate_ids = df["id"].duplicated().sum()

    feature_data = df.drop(columns=["id", "diagnosis"])

    duplicate_features = feature_data.duplicated().sum()

    print("Duplicate rows:", duplicate_rows)
    print("Duplicate IDs:", duplicate_ids)
    print("Duplicate feature rows:", duplicate_features)
    
    
    print("\n--- Invalid Values ---")

    negative_values = (feature_data < 0).sum()

    print("Negative values per feature:")
    print(negative_values)

    print("Total negative values:", negative_values.sum())
    
    
    
    print("\n--- Zero Values ---")

    zero_values = (feature_data == 0).sum()

    print("Zero values per feature:")
    print(zero_values)

    print("Total zero values:", zero_values.sum())
    
    
    zero_rows = (feature_data == 0).any(axis=1)

    print("Samples containing zeros:", zero_rows.sum())
    
    print("\n--- Infinite Values ---")

    infinite_values = np.isinf(feature_data).sum()

    print("Infinite values per feature:")
    print(infinite_values)

    print("Total infinite values:", infinite_values.sum())
    
    print("\n--- Domain Constraints ---")

    positive_features = [
        "radius_mean",
        "perimeter_mean",
        "area_mean",
        "radius_worst",
        "perimeter_worst",
        "area_worst",
    ]

    invalid_domain_values = (
        df[positive_features] <= 0
    ).sum()

    print(invalid_domain_values)

    print(
        "Total domain violations:",
        invalid_domain_values.sum()
    )
    
    print("\n--- Logical Consistency ---")

    total_violations = 0
    
    for feature in BASE_FEATURES:
    
        violations = (
            df[f"{feature}_worst"] < df[f"{feature}_mean"]
        ).sum()
    
        total_violations += violations
    
        print(f"{feature}: {violations}")
    
    print("Total logical violations:", total_violations)


if __name__ == "__main__":
    main()
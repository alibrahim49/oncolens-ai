from src.data_loader import load_data, RAW_DATA_PATH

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

    file_hash = calculate_file_hash(RAW_DATA_PATH)

    print("Dataset validation passed.")
    print("Dataset shape:", df.shape)
    print("SHA-256:", file_hash)


if __name__ == "__main__":
    main()
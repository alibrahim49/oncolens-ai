import pandas as pd
from src.data_loader import COLUMN_NAMES
import hashlib
from pathlib import Path


def validate_shape(df: pd.DataFrame) -> None:

    expected_shape = (569, 32)

    if df.shape != expected_shape:
        raise ValueError(
            f"Expected {expected_shape}, but got {df.shape}"
        )
        
        
def validate_columns(df: pd.DataFrame) -> None:

    if df.columns.tolist() != COLUMN_NAMES:
        raise ValueError("Invalid column names or order.")
    
    

def validate_target(df: pd.DataFrame) -> None:

    expected_labels = {"B", "M"}

    actual_labels = set(df["diagnosis"].unique())

    if actual_labels != expected_labels:
        raise ValueError(
            f"Invalid target labels: {actual_labels}"
        )
        
        
def calculate_file_hash(file_path: Path) -> str:

    file_content = file_path.read_bytes()

    file_hash = hashlib.sha256(file_content).hexdigest()

    return file_hash
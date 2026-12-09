
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "wdbc.data"


BASE_FEATURES = [
    "radius",
    "texture",
    "perimeter",
    "area",
    "smoothness",
    "compactness",
    "concavity",
    "concave_points",
    "symmetry",
    "fractal_dimension",
]

COLUMN_NAMES = (
    ["id", "diagnosis"]
    + [f"{feature}_mean" for feature in BASE_FEATURES]
    + [f"{feature}_se" for feature in BASE_FEATURES]
    + [f"{feature}_worst" for feature in BASE_FEATURES]
)


def load_data() -> pd.DataFrame:
    df = pd.read_csv(
        RAW_DATA_PATH,
        header=None,
        names=COLUMN_NAMES,
    )

    return df



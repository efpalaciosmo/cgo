import pandas as pd


def main():
    print("Hello from cgo!")

def read_csv(path: str) -> pd.DataFrame:
    for enc in ["utf-8", "latin-1"]:
        try:
            return pd.read_csv(path, encoding=enc)
        except UnicodeDecodeError:
            continue

    raise UnicodeDecodeError("utf-8", b"", 0, 1, f"Unable to read the file {path} with utf-8 or latin-1 encoding.")

def minmax(series, higher_is_better=True):
    """
    Normaliza una serie entre 0 y 1.
    """
    series = series.astype(float)

    if series.nunique(dropna=True) <= 1:
        return pd.Series(1, index=series.index)

    normalized = (series - series.min()) / (series.max() - series.min())

    if higher_is_better:
        return normalized

    return 1 - normalized

if __name__ == "__main__":
    main()


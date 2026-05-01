import pandas as pd


def main():
    print("Hello from cgo!")


if __name__ == "__main__":
    main()


def read_csv(path: str) -> pd.DataFrame:
    for enc in ["utf-8", "latin-1"]:
        try:
            return pd.read_csv(path, encoding=enc)
        except UnicodeDecodeError:
            continue

    raise UnicodeDecodeError("utf-8", b"", 0, 1, f"Unable to read the file {path} with utf-8 or latin-1 encoding.")
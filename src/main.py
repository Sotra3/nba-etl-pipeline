from extract import extract_data
from transform import transform_data
from checks import run_checks


def main():
    raw_data = extract_data()
    transformed_data = transform_data(raw_data.copy())
    run_checks(transformed_data)
    print("Data checks passed.")

    for name, transformed_df in transformed_data.items():
        raw_df = raw_data[name]
        print(f"\n{name}:")
        print(f"Rows: {len(raw_df)} -> {len(transformed_df)}")
        print(f"Rows removed: {len(raw_df) - len(transformed_df)}")

        changed_types = [
            f"{column}: {raw_df[column].dtype} -> {transformed_df[column].dtype}"
            for column in raw_df.columns.intersection(transformed_df.columns)
            if raw_df[column].dtype != transformed_df[column].dtype
        ]
        if changed_types:
            print("Changed data types:")
            for change in changed_types:
                print(f"  {change}")

        print("Sample transformed rows:")
        print(transformed_df.head(3))


if __name__ == "__main__":
    main()
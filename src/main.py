from extract import extract_data
from transform import transform_data
from checks import run_checks
from load import create_tables, load_data


def main():
    raw_data = extract_data()
    transformed_data = transform_data(raw_data.copy())
    run_checks(transformed_data)

    create_tables()
    load_data(transformed_data)
    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    main()
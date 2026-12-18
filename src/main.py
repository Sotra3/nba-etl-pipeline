from extract import extract_data


def main():
    data = extract_data()

    for name, df in data.items():
        print(f"\n{name}: {df.shape[0]} redova, {df.shape[1]} kolona")
        print(df.head(5))


if __name__ == "__main__":
    main()
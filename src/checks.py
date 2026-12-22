import pandas as pd


def run_checks(data: dict[str, pd.DataFrame]) -> None:
    key_columns = {
        "team": "id",
        "player": "id",
        "game": "game_id",
        "common_player_info": "person_id",
    }

    for table, column in key_columns.items():
        if table not in data:
            raise ValueError(f"Missing required table: {table}")

        _check_not_null(data[table], column, table)
        _check_unique(data[table], column, table)

    _check_foreign_key(
        data["common_player_info"],
        "person_id",
        data["player"],
        "id",
        "common_player_info.person_id -> player.id",
    )


def _check_not_null(df: pd.DataFrame, column: str, table: str) -> None:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {table}.{column}")

    null_count = int(df[column].isna().sum())
    if null_count:
        raise ValueError(f"{table}.{column} contains {null_count} null value(s)")


def _check_unique(df: pd.DataFrame, column: str, table: str) -> None:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {table}.{column}")

    duplicate_values = df.loc[
        df[column].duplicated(keep=False), column
    ].drop_duplicates()
    if not duplicate_values.empty:
        examples = duplicate_values.head(5).tolist()
        raise ValueError(
            f"{table}.{column} contains duplicate values, for example: {examples}"
        )


def _check_foreign_key(child: pd.DataFrame, child_column: str, parent: pd.DataFrame, parent_column: str, relationship: str) -> None:
    if child_column not in child.columns:
        raise ValueError(f"Missing foreign key column: {child_column}")
    if parent_column not in parent.columns:
        raise ValueError(f"Missing referenced key column: {parent_column}")

    unmatched_values = child.loc[
        child[child_column].notna()
        & ~child[child_column].isin(parent[parent_column]),
        child_column,
    ].drop_duplicates()
    if not unmatched_values.empty:
        examples = unmatched_values.head(5).tolist()
        raise ValueError(
            f"{relationship} contains unmatched values, for example: {examples}"
        )

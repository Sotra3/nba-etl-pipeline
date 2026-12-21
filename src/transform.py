import pandas as pd 


def _clean_text_columns(data: pd.DataFrame) -> pd.DataFrame:
    data = data.copy()
    normalized_columns = (
        data.columns.str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )
    if normalized_columns.has_duplicates:
        raise ValueError("Column name normalization created duplicate column names.")
    data.columns = normalized_columns

    text_columns = data.select_dtypes(include="object").columns
    data[text_columns] = data[text_columns].apply(
        lambda column: column.str.strip().str.replace(r"\s+", " ", regex=True)
    )
    data[text_columns] = data[text_columns].replace("", pd.NA)
    data = data.drop_duplicates()
    return data


def transform_data(data:dict):
    data["game"] = transform_game(data["game"])
    data["player"] = transform_player(data["player"])
    data["team"] = transform_team(data["team"])
    data["common_player_info"] = transform_common_player_info(data["common_player_info"])
    return data

def transform_game(game:pd.DataFrame) -> pd.DataFrame:
    transformed_game = _clean_text_columns(game)
    transformed_game["game_date"] = pd.to_datetime(transformed_game["game_date"])
    transformed_game["season_type"] = transformed_game["season_type"].replace("All Star", "All-Star")
    transformed_game = transformed_game.drop_duplicates()
    return transformed_game

def transform_player(player:pd.DataFrame) -> pd.DataFrame:
    transformed_player = _clean_text_columns(player)
    transformed_player["is_active"] = transformed_player["is_active"].astype(bool)
    return transformed_player

def transform_team(team: pd.DataFrame) -> pd.DataFrame:
    transformed_team = _clean_text_columns(team)
    transformed_team["year_founded"] = transformed_team["year_founded"].astype(int)
    return transformed_team

def transform_common_player_info(player_info:pd.DataFrame) -> pd.DataFrame:
    transformed_player_info = _clean_text_columns(player_info)
    height = transformed_player_info["height"]
    height = height.str.replace(
        r"""^(\d+)\s*['′]\s*(\d+)\s*["″]?$""", r"\1-\2", regex=True,) 
    height = height.str.replace(r"\s*-\s*", "-", regex=True)
    transformed_player_info["height"] = height
    transformed_player_info["birthdate"] = pd.to_datetime(transformed_player_info["birthdate"])
    transformed_player_info["weight"] = transformed_player_info["weight"].astype("Int64")
    transformed_player_info["season_exp"] = transformed_player_info["season_exp"].astype(int)
    transformed_player_info["from_year"] = transformed_player_info["from_year"].astype("Int64")
    transformed_player_info["to_year"] = transformed_player_info["to_year"].astype("Int64")


    return transformed_player_info
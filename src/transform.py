import pandas as pd 

def transform_data(data:dict):
    data["game"] = transform_game(data["game"])
    data["player"] = transform_player(data["player"])
    data["team"] = transform_team(data["team"])
    data["common_player_info"] = transform_common_player_info(data["common_player_info"])
    return data

def transform_game(game:pd.DataFrame) -> pd.DataFrame:
    pass

def transform_player(player:pd.DataFrame) -> pd.DataFrame:
    pass

def transform_team(team: pd.DataFrame) -> pd.DataFrame:
    team = team.copy()

    text_columns = team.select_dtypes(include="object").columns
    team[text_columns] = team[text_columns].apply(lambda column: column.str.strip())

    return team

def transform_common_player_info(player_info:pd.DataFrame) -> pd.DataFrame:
    pass
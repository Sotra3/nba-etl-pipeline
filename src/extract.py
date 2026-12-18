import pandas as pd
from config import DATA_DIR

def extract_data():
    result={}
    game_file = DATA_DIR / "game.csv"
    game_data = pd.read_csv(game_file)
    player_file = DATA_DIR / "player.csv"
    player_data = pd.read_csv(player_file)
    team_file = DATA_DIR / "team.csv"
    team_data = pd.read_csv(team_file)
    player_info_file = DATA_DIR / "common_player_info.csv"
    player_info_data = pd.read_csv(player_info_file)
    
    result["game"] = game_data
    result["player"] = player_data
    result["team"] = team_data
    result["common_player_info"] = player_info_data
    return result
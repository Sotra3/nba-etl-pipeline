from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    Date,
    Float,
    ForeignKey,
    Integer,
    MetaData,
    Table,
    Text,
)
import os
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text
from config import PROJECT_ROOT

load_dotenv(PROJECT_ROOT / ".env")

engine = create_engine(
    URL.create(
        "postgresql+psycopg",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.environ["POSTGRES_DB"],
    )
)

metadata = MetaData()

def create_tables()-> None:
    metadata.create_all(engine)

def load_data(data:dict)->None:
    with engine.begin() as connection:
        connection.execute(
            text("TRUNCATE TABLE common_player_info, player, game, team")
        )
        data["team"].to_sql("team", con=connection, if_exists="append", index=False)
        data["game"].to_sql("game", con=connection, if_exists="append", index=False)
        data["player"].to_sql("player", con=connection, if_exists="append", index=False)
        data["common_player_info"].to_sql(
            "common_player_info", con=connection, if_exists="append", index=False
        )

team_table = Table(
    "team",
    metadata,
    Column("id", BigInteger, primary_key=True),
    Column("full_name", Text, nullable=False),
    Column("abbreviation", Text, nullable=False),
    Column("nickname", Text),
    Column("city", Text),
    Column("state", Text),
    Column("year_founded", Integer),
)

game_table = Table(
    "game",
    metadata,
    Column("season_id", Integer, nullable=False),
    Column("team_id_home", BigInteger, nullable=False),
    Column("team_abbreviation_home", Text, nullable=False),
    Column("team_name_home", Text, nullable=False),
    Column("game_id", BigInteger, primary_key=True),
    Column("game_date", Date, nullable=False),
    Column("matchup_home", Text, nullable=False),
    Column("wl_home", Text, nullable=True),
    Column("min", Integer, nullable=False),
    Column("fgm_home", Float, nullable=True),
    Column("fga_home", Float, nullable=True),
    Column("fg_pct_home", Float, nullable=True),
    Column("fg3m_home", Float, nullable=True),
    Column("fg3a_home", Float, nullable=True),
    Column("fg3_pct_home", Float, nullable=True),
    Column("ftm_home", Float, nullable=True),
    Column("fta_home", Float, nullable=True),
    Column("ft_pct_home", Float, nullable=True),
    Column("oreb_home", Float, nullable=True),
    Column("dreb_home", Float, nullable=True),
    Column("reb_home", Float, nullable=True),
    Column("ast_home", Float, nullable=True),
    Column("stl_home", Float, nullable=True),
    Column("blk_home", Float, nullable=True),
    Column("tov_home", Float, nullable=True),
    Column("pf_home", Float, nullable=True),
    Column("pts_home", Float, nullable=False),
    Column("plus_minus_home", Integer, nullable=False),
    Column("video_available_home", Integer, nullable=False),
    Column("team_id_away", BigInteger, nullable=False),
    Column("team_abbreviation_away", Text, nullable=False),
    Column("team_name_away", Text, nullable=False),
    Column("matchup_away", Text, nullable=False),
    Column("wl_away", Text, nullable=True),
    Column("fgm_away", Float, nullable=True),
    Column("fga_away", Float, nullable=True),
    Column("fg_pct_away", Float, nullable=True),
    Column("fg3m_away", Float, nullable=True),
    Column("fg3a_away", Float, nullable=True),
    Column("fg3_pct_away", Float, nullable=True),
    Column("ftm_away", Float, nullable=True),
    Column("fta_away", Float, nullable=True),
    Column("ft_pct_away", Float, nullable=True),
    Column("oreb_away", Float, nullable=True),
    Column("dreb_away", Float, nullable=True),
    Column("reb_away", Float, nullable=True),
    Column("ast_away", Float, nullable=True),
    Column("stl_away", Float, nullable=True),
    Column("blk_away", Float, nullable=True),
    Column("tov_away", Float, nullable=True),
    Column("pf_away", Float, nullable=True),
    Column("pts_away", Float, nullable=False),
    Column("plus_minus_away", Integer, nullable=False),
    Column("video_available_away", Integer, nullable=False),
    Column("season_type", Text, nullable=False)
)



player_table = Table(
    "player",
    metadata,
    Column("id", BigInteger,primary_key=True),
    Column("full_name", Text, nullable=False),
    Column("first_name", Text, nullable=True),
    Column("last_name", Text, nullable=False),
    Column("is_active", Boolean, nullable=False)
)

common_player_info_table = Table(
    "common_player_info",
    metadata,
    Column("person_id", BigInteger, ForeignKey("player.id"), primary_key=True),
    Column("first_name", Text, nullable=True),
    Column("last_name", Text, nullable=False),
    Column("display_first_last", Text, nullable=True),
    Column("display_last_comma_first", Text, nullable=True),
    Column("display_fi_last", Text, nullable=True),
    Column("player_slug", Text, nullable=True),
    Column("birthdate", Date, nullable=True),
    Column("school", Text, nullable=True),
    Column("country", Text, nullable=True),
    Column("last_affiliation", Text, nullable=True),
    Column("height", Text, nullable=True),
    Column("weight", Integer, nullable=True),
    Column("season_exp", Integer, nullable=False),
    Column("jersey", Text, nullable=True),
    Column("position", Text, nullable=True),
    Column("rosterstatus", Text, nullable=True),
    Column("games_played_current_season_flag", Text, nullable=True),
    Column("team_id", BigInteger, nullable=True),
    Column("team_name", Text, nullable=True),
    Column("team_abbreviation", Text, nullable=True),
    Column("team_code", Text, nullable=True),
    Column("team_city", Text, nullable=True),
    Column("playercode", Text, nullable=True),
    Column("from_year", Integer, nullable=True),
    Column("to_year", Integer, nullable=True),
    Column("dleague_flag", Text, nullable=True),
    Column("nba_flag", Text, nullable=True),
    Column("games_played_flag", Text, nullable=True),
    Column("draft_year", Text, nullable=True),
    Column("draft_round", Text, nullable=True),
    Column("draft_number", Text, nullable=True),
    Column("greatest_75_flag", Text, nullable=True)
  )
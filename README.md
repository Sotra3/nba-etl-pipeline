Download and extract the project ZIP. Open a terminal in the project folder and make sure Docker Desktop is running.

Run:
docker compose up --build --abort-on-container-exit --exit-code-from etl

If the full CSV dataset is not in data/, the project runs with the sample files in examples/data/.

To use the full dataset, download it from Kaggle (https://www.kaggle.com/datasets/wyattowalsh/basketball) and place team.csv, game.csv, player.csv, and common_player_info.csv in data/. Then run the command above again.
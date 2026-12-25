Download and extract the project ZIP. Open a terminal in the project folder and make sure Docker Desktop is running.

Run:
docker compose up --build --abort-on-container-exit --exit-code-from etl

If the full CSV dataset is not in data/, the project runs with the sample files in examples/data/.

To use the full dataset, download it from Kaggle (https://www.kaggle.com/datasets/wyattowalsh/basketball) and place team.csv, game.csv, player.csv, and common_player_info.csv in data/. Then run the command above again.

## Data attribution

The NBA dataset is published by [wyattowalsh on Kaggle](https://www.kaggle.com/datasets/wyattowalsh/basketball) under the [CC BY-SA 4.0 license](https://creativecommons.org/licenses/by-sa/4.0/). The data has been cleaned, transformed, and sampled for this project. The dataset and data included in the Power BI report are shared under CC BY-SA 4.0. The project code is licensed under MIT; see [LICENSE](LICENSE).
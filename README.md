# 🍄 Poisonous Mushroom Predictor

A Streamlit app that predicts whether a mushroom is poisonous from 14 characteristics, such as its cap shape, gill colour, stem size and habitat. The model is a Random Forest classifier built with scikit-learn.

> [!WARNING]
> This is a learning project trained on simulated data. **Never use it to decide whether a real mushroom is safe to eat.**

![Screenshot of the Poisonous Mushroom Predictor app](Mush.png)

## Results

The model scores over **99.9% accuracy** on a held-out test set (30% of the data, 18,321 mushrooms).

A score this high reflects the dataset: its 61,069 mushrooms were generated from descriptions of 173 species, so the patterns are much cleaner than in nature.

## Run it on your computer

You need [Git](https://git-scm.com/downloads) and [Python 3.11](https://www.python.org/downloads/).

**1. Clone the repository**

The trained model is included, so the folder takes up about 125 MB.

```bash
git clone --depth 1 https://github.com/kelvinpurdom/MushroomPrediction.git
cd MushroomPrediction
```

**2. Create and activate a virtual environment**

macOS or Linux:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

**3. Install the packages**

```bash
pip install "scikit-learn==1.1.3" "numpy<1.24" "pandas<2" joblib streamlit
```

Keep scikit-learn at 1.1.3, because the saved model was created with that version. Use this command rather than `requirements.txt`, which pins older packages that don't install on Python 3.11.

**4. Start the app**

```bash
streamlit run streamlit.py
```

It opens in your browser at <http://localhost:8501>. Choose the mushroom's characteristics, then click **Is This Mushroom Poisonous?** Press `Ctrl+C` in the terminal to stop it.

## Retrain the model (optional)

1. Download the [Secondary Mushroom dataset](https://archive.ics.uci.edu/dataset/848/secondary+mushroom+dataset) and unzip it.
2. Copy `secondary_data.csv` into the `raw_data` folder.
3. Run `python model.py`.

This prints the test accuracy and replaces `pipe_rf_model.sav` with the new model.

## How it works

1. Six columns are dropped, leaving 14 features.
2. Numbers are scaled with `MinMaxScaler`, and categories are encoded with `OneHotEncoder`.
3. A Random Forest with 1,000 trees (maximum depth 30) is trained on 70% of the data.
4. The whole pipeline is saved with `joblib`, and the app loads it to make predictions.

## Project files

| File | What it does |
| --- | --- |
| `streamlit.py` | The app |
| `prediction.py` | Loads the saved model and makes a prediction |
| `model.py` | Trains, tests and saves the model |
| `pipe_rf_model.sav` | The trained model |
| `raw_data/secondary_data_meta.txt` | Description of every column in the dataset |

## Data

[Secondary Mushroom dataset](https://archive.ics.uci.edu/dataset/848/secondary+mushroom+dataset), created by Dennis Wagner and hosted by the UCI Machine Learning Repository.

## Author

Made by [Kelvin Purdom](https://github.com/kelvinpurdom). You can also find me on [LinkedIn](https://www.linkedin.com/in/kelvinpurdom/).

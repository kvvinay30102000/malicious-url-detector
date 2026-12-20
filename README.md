# Malicious URL Detector

A machine learning project that classifies URLs as **benign**, **phishing**, **malware** or **defacement**, using only features extracted from the URL text. It includes a Flask web app where you paste a URL and get a verdict.

## How it works

1. **Feature extraction** (`src/features.py`): each URL is turned into 13 numbers, including its length, host length, path length, dots, hyphens, digits, special characters, folder depth, subdomains, raw IP host, HTTPS, `@` sign, and suspicious words (login, verify, paypal, ...).
2. **Training** (`src/train.py`): a Random Forest (100 trees, balanced class weights) is trained on 80% of the data and tested on the other 20%.
3. **Web app** (`app/app.py`): Flask loads the saved model and classifies URLs typed into a simple web page.

## Dataset

[Malicious URLs dataset](https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset) (Kaggle, `malicious_phish.csv`): 651,191 URLs, 641,119 after removing duplicates.

| Type | Count |
|---|---|
| benign | 428,103 |
| defacement | 96,457 |
| phishing | 94,111 |
| malware | 32,520 |

The dataset is not included in this repo. Download it and place it at `data/malicious_phish.csv`.

## Results

Test set: 128,224 URLs the model never saw during training.

**Overall accuracy: 93.2%**

| Type | Precision | Recall | F1 |
|---|---|---|---|
| benign | 0.97 | 0.94 | 0.95 |
| defacement | 0.94 | 0.97 | 0.95 |
| malware | 0.95 | 0.92 | 0.93 |
| phishing | 0.76 | 0.88 | 0.82 |

## Limitations

- **Phishing is the hardest class.** Phishing URLs are designed to look normal, so text-only features can't always separate them. About 1 in 4 phishing alerts is a false alarm.
- **Dataset quirks.** Many benign URLs in this dataset are stored without `http://` or `https://`, so features like `has_https` partly learn how the data was collected. Real-world accuracy is likely lower than the test score.
- The model looks only at the URL text. It doesn't visit the page or check domain age or reputation.

## Project structure

```
malicious-url-detector/
├── app/app.py          # Flask web app
├── src/features.py     # URL -> 13 numeric features
├── src/train.py        # trains and evaluates the model, saves model.pkl
├── data/               # put malicious_phish.csv here (not tracked)
├── requirements.txt
└── README.md
```

## How to run

```bash
git clone https://github.com/kvvinay30102000/malicious-url-detector.git
cd malicious-url-detector
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# download the dataset into data/malicious_phish.csv
python src/train.py      # creates model.pkl (a few minutes)
python app/app.py        # then open http://127.0.0.1:5001
```

## Tech stack

Python 3.12, pandas, scikit-learn, tldextract, joblib, Flask.

## Possible improvements

- Add domain-based features (domain age, WHOIS, DNS records).
- Try character-level models (TF-IDF on URL n-grams) or gradient boosting.
- Use a cleaner, more recent dataset to reduce collection bias.

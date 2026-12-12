# Sentiment Analysis

A Streamlit dashboard that analyzes customer review sentiment using a pretrained DistilBERT model from Hugging Face.

## Features

- Upload CSV files containing customer reviews
- Analyze sentiment as `POSITIVE` or `NEGATIVE`
- View positive, negative, and average-confidence metrics
- Search and filter review results
- Export analyzed reviews as a CSV file
- Cache the model and analysis results for faster repeated use

## Project Structure

```text
sentiment_analysis/
├── app.py                    # Streamlit entry point
├── requirements.txt          # Python dependencies
├── Data/
│   └── sample_reviews.csv
├── POC/
│   ├── NLP.ipynb
│   ├── notebook.ipynb
│   └── transformers.ipynb
└── Src/
    └── modules/
        ├── __init__.py
        ├── data.py           # CSV loading and validation
        ├── metric.py         # Summary metrics
        └── model.py          # Hugging Face sentiment pipeline
```

## Requirements

- Python 3.10 or newer
- Internet access on the first run to download the model
- PyTorch, compatible NumPy, pandas, Streamlit, and Transformers

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the App

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal, usually `http://localhost:8501`.

## CSV Format

The uploaded file must contain a column named exactly `review`:

```csv
review
The product quality was excellent.
The package arrived damaged.
Customer support was very helpful.
```

Blank review values are ignored during analysis.

## How It Works

1. `data.py` loads the CSV and validates the `review` column.
2. `model.py` loads `distilbert-base-uncased-finetuned-sst-2-english` through a Hugging Face Transformers pipeline.
3. Reviews are processed in batches and returned with sentiment labels and confidence scores.
4. `metric.py` calculates total, positive, negative, and positive-share metrics.
5. `app.py` displays the dashboard and provides search, filtering, and CSV export.

## Model Behavior

The model classifies text as `POSITIVE` or `NEGATIVE`. Confidence is the model's probability score for the assigned label.

Model predictions can be imperfect, especially for sarcasm, mixed sentiment, domain-specific language, or short text. Results should be treated as analytical assistance rather than definitive judgments.

## Troubleshooting

### NumPy and pandas import error

Keep NumPy below version 2 when using an older pandas or pyarrow build:

```bash
python -m pip install "numpy<2"
```

### Hugging Face model download fails

Confirm that the environment has internet access and can reach Hugging Face. The model is downloaded and cached after the first successful request.

### Missing review column

Make sure the CSV header contains `review` in lowercase and with no extra spaces.

### Streamlit port is occupied

Use another port:

```bash
python -m streamlit run app_ui.py --server.port 8502
```

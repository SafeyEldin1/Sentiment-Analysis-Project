import pandas as pd
import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_model():
    return pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english",
    )


@st.cache_data
def analyzie_sentment(reviews: list[str], batch_size: int = 32) -> pd.DataFrame:
    """Analyze reviews and return sentiment labels and confidence scores."""
    if not reviews:
        return pd.DataFrame(columns=["review", "sentiment", "confidence"])

    if batch_size < 1:
        raise ValueError("batch_size must be at least 1")

    model = load_model()

    results = []
    for i in range(0, len(reviews), batch_size):
        batch = reviews[i:i + batch_size]
        batch_results = model(batch)

        for review, prediction in zip(batch, batch_results):
            results.append(
                {
                    "review": review,
                    "sentiment": prediction["label"],
                    "confidence": prediction["score"],
                }
            )
    return pd.DataFrame(results)
import pandas as pd

def generate_metric(results:pd.DataFrame)-> dict:

    """ generate metrics from the results and return a dictionary with the metrics"""
    total_reviews = len(results)
    pos_reviews = int((results['sentiment']=="POSITIVE").sum())
    neg_reviews = int((results['sentiment']=="NEGATIVE").sum())

    pos_precentage = round((pos_reviews / total_reviews) * 100, 1) if total_reviews else 0.0

    return {
        "total_reviews": total_reviews,
        "positive_reviews": pos_reviews,
        "negative_reviews": neg_reviews,
        "positive_percentage": pos_precentage
    }

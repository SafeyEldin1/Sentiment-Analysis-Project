import pandas as pd

def load_data(file_buffer) -> pd.DataFrame:
    """ load data from a csv file buffer and return a pandas dataframe
    Args:
        file_buffer (io.BytesIO): csv file buffer
        
        Returns:
        pd.DataFrame: pandas dataframe
    """
    try:
        return pd.read_csv(file_buffer)
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError) as exc:
        raise ValueError("The uploaded file is not a valid readable CSV.") from exc



def validate_data(data:pd.DataFrame)-> tuple[bool, str]:
    """ validate the data and return a tuple of (is_valid, error_message)"""
    if data.empty:
        return False, "The CSV file is empty."

    if "review" not in data.columns:
        return False, "Missing 'review' column. Please add a column named exactly 'review'."

    reviews = data["review"].astype("string").str.strip()
    if reviews.isna().all() or (reviews == "").all():
        return False, "The 'review' column contains no review text."

    return True, ""
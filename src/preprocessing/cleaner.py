import re

def clean_transcript(text: str) -> str:
    """
    Clean the transcript text by removing timestamps and special characters.

    Args:
        text (str): The raw transcript text.
    """
    text = re.sub(r'\[\d{2}:\d{2}:\d{2}\]', '', text)  # Remove timestamps like [00:00:00]
    text = re.sub(r'[^a-zA-Z0-9\s.,!?]', '', text)  # Remove special characters except basic punctuation
    text = re.sub(r'\s+', ' ', text).strip()  # Replace multiple spaces with a single space and trim
    text = text.lower()  # Convert to lowercase

    fillers = ['um', 'uh', 'like', 'you know', 'so', 'actually', 'basically']
    for filler in fillers:
        text = text.replace(filler,"")  # Remove filler words
        
    text = re.sub(r'\s+', ' ', text).strip()  # Clean up any extra spaces after removing fillers 

    return text

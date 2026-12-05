import re

def preprocessing(text):
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Join words broken across lines by hyphenation
    text = re.sub(r"(\w+)-\n(\w+)", r"\1\2", text)

    # Join ordinary line breaks while preserving paragraphs
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

    return text.strip()
    
    
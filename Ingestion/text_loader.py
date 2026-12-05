from pathlib import Path
from .pdf_loader import loader

documents = loader()

for doc in documents:
    print(doc.page_content)
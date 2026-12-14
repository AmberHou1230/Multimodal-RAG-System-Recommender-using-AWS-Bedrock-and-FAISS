"""Build the local FAISS index from the synthetic menu."""
import csv
from pathlib import Path

import boto3
from langchain_community.embeddings import BedrockEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

ROOT = Path(__file__).resolve().parent


def load_menu():
    with (ROOT / "data" / "demo_menu.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [
        Document(
            page_content="\n".join(f"{field}: {value}" for field, value in row.items()
                                   if field != "image_path"),
            metadata=row,
        )
        for row in rows
    ]


def main():
    embeddings = BedrockEmbeddings(
        client=boto3.client("bedrock-runtime"),
        model_id="amazon.titan-embed-text-v2:0",
    )
    FAISS.from_documents(load_menu(), embeddings).save_local(str(ROOT / "output" / "faiss_index"))


if __name__ == "__main__":
    main()

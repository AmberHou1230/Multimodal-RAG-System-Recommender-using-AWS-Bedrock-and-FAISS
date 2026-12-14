# Multimodal RAG for Food Recommendations with AWS Bedrock and FAISS

## Business Objective

Restaurant menus are often searched by dish names and descriptions. An image can convey details about ingredients, presentation, and style that a customer may have difficulty describing. This project lets users query a menu with text, a photo, or both.

## Goal

Build a conversational retrieval-augmented generation (RAG) application that uses menu descriptions and visual descriptions to retrieve dishes relevant to a user's stated preferences.

## Data Description

The source project pairs menu images with structured records covering cuisine, ingredients, nutrition, dietary warnings, price, serving size, and ratings. The portfolio demo includes three synthetic menu records to make the index rebuildable. It accepts photos as query inputs, though the synthetic menu contains no item photos. Dietary matches depend on the quality of the underlying menu metadata.

## Tech Stack

| Component | Technology |
| --- | --- |
| Interface | Python, Streamlit |
| Image description and response generation | Claude 3 Sonnet through Amazon Bedrock |
| Text embeddings and search | Amazon Titan Text Embeddings V2, FAISS |
| Data storage in the source design | Amazon S3 |
| Application integration | Boto3, LangChain Community |

## Architecture

![Original multimodal RAG architecture from the solution methodology](architecture.png)

The diagram shows the source design. The public demo reads synthetic menu metadata from a local CSV and builds its own FAISS index.

## Approach

1. **Read and preprocess the menu data.** Pair menu records with dish images. The source design uses S3 to stage images and metadata.
2. **Process images.** Use Claude Sonnet to describe an uploaded dish image and combine that description with the user's query. The source design also describes catalog images before indexing.
3. **Build and query the vector index.** Use Titan to embed menu descriptions and queries. FAISS returns the closest menu records.
4. **Generate grounded recommendations.** Use Claude to check retrieved candidates against the user's preferences and summarize relevant dishes.
5. **Serve text and image queries in Streamlit.** Accept a written question or a photo, retrieve candidates, and display the suggested dishes with the available menu metadata.

## Project Files

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Streamlit interface, Bedrock client, FAISS retrieval, and recommendation display |
| [utils.py](utils.py) | Image description, query rewriting, relevance checks, and response generation |
| [build_index.py](build_index.py) | Builds the local FAISS index from demo menu records |
| [data/demo_menu.csv](data/demo_menu.csv) | Synthetic records for repeatable setup |
| [requirements.txt](requirements.txt) | Source project's Python dependency versions |
| [architecture.png](architecture.png) | Original architecture figure from the supplied solution methodology |

## Run Locally

Use Python 3.10 and an AWS configuration with access to the Bedrock models referenced in the code. Model invocation may incur AWS charges.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build_index.py
streamlit run app.py
```

Try asking for a vegetarian bowl or uploading a dish photo. Build the index locally and use that trusted copy when running the app.

Source: supplied **Build a Multimodal RAG System using AWS Bedrock and FAISS** project and solution methodology.

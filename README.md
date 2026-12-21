# AI Text Summarizer

## Project Description
This project uses Artificial Intelligence to generate short summaries from long text inputs. Users can select short, medium, or long summary lengths.

## Technologies Used
- Python 3.11
- Hugging Face Transformers
- PyTorch
- DistilBART Model

## Model Used
The project uses `sshleifer/distilbart-cnn-12-6`, a pretrained text summarization model.

## Prompt and Input
The user provides text through the command-line interface and selects the required summary length. The model processes the input and generates a summary.

## Features
- Accepts user text.
- Supports short, medium, and long summaries.
- Handles empty input.
- Rejects excessively long input.
- Tests five sample topics.
- Saves generated summaries in a CSV file.

## Evaluation
The generated summaries were reviewed for factual accuracy and preservation of important information across six examples.

## How to Run
Install dependencies:

`py -3.11 -m pip install -r requirements.txt`

Run the project:

`py -3.11 main.py`

## Output
Generated summaries are saved in `outputs/summary_results.csv`.

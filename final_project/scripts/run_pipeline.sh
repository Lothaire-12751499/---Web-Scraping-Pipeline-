#!/usr/bin/env bash
set -e
scrapy crawl books -O data/raw/books.jsonl
python -m src.processing.jsonl_to_csv --input data/raw/books.jsonl --output data/processed/books.csv

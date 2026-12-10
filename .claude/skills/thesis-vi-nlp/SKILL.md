---
name: thesis-vi-nlp
description: Handling Vietnamese text in NLP/LLM/RAG experiments — Unicode normalization (NFC vs NFD, tone-mark placement), syllable vs word segmentation, PhoBERT input requirements and length limits, tokenizer and embedding choices for Vietnamese retrieval, BM25 on Vietnamese, and Vietnamese datasets. Use this whenever the data, queries, documents or evaluation involve Vietnamese, when building a Vietnamese RAG or QA pipeline, when scores look oddly low on Vietnamese text, or when choosing a Vietnamese embedding model or benchmark.
license: MIT
---

# Vietnamese text in the thesis pipeline

Vietnamese has properties that quietly change results: diacritics that can be encoded in two ways, words made of several space-separated syllables, and models that expect pre-segmented input. If preprocessing differs between indexing and querying, or between a baseline and the proposed system, the comparison is not fair. Decide preprocessing once, apply it everywhere, and record it in the thesis (ACL checklist C4).

Facts below marked **(verify)** come from general knowledge, not from a lookup in this workspace. Check them against the model card or paper before relying on them, and cite the paper, not this file.

## 1. Unicode normalization: do it first, everywhere

- The same visible word can be stored precomposed (NFC: one code point for "ệ") or decomposed (NFD: the base letter plus combining marks). Text copied from PDFs, Word files and websites mixes the two. A string match, a BM25 lookup or a tokenizer then treats identical words as different.
- **Default:** apply `unicodedata.normalize("NFC", text)` to corpus, queries, labels and model outputs, before any other step.
- **Tone-mark placement varies:** "hoà" vs "hòa", "thuý" vs "thúy" (old and new style). NFC does not unify these. If the data mixes styles, choose one convention and map to it. Say which, and test on a sample, since the mapping rules have exceptions.
- **Quick check for mixed forms in a file:**
  ```python
  import unicodedata, sys
  t = open(sys.argv[1], encoding="utf-8").read()
  print("NFC already:", t == unicodedata.normalize("NFC", t))
  ```

## 2. Syllables vs words

- Spaces in Vietnamese separate syllables, not words. A word like "học sinh" ("student") has two syllables. Word segmenters join the syllables of one word with "_" ("học_sinh").
- **PhoBERT expects word-segmented input** (verify). Its authors recommend the VnCoreNLP RDRSegmenter; segment with the same tool used in pre-training. Feeding raw syllable text to PhoBERT degrades it.
- **Other options:**
  - Multilingual models (e.g. XLM-R, multilingual E5, BGE-M3; verify Vietnamese coverage on each model card) take raw text and do their own subword tokenization.
  - Do not word-segment for them unless the model card says to.
- **BM25:** compare syllable-level and word-level tokenization as an explicit, reported choice. Different papers use different settings, so this is a frequent source of baseline mismatch.

## 3. Length limits

- PhoBERT-base and PhoBERT-large have a maximum input length of 256 subword tokens (verify), shorter than the common 512. For retrieval, chunk documents to fit, and report the chunk size and overlap.
- **Long-context embedding models:** check their real limits and the language mix of their training data before claiming they suit long Vietnamese documents.

## 4. Evaluation details that move scores

- Normalize predictions and gold answers the same way (NFC, casing, punctuation) before EM/F1. Keep diacritics. Removing them merges distinct words ("ma", "má", "mà", "mả", "mã", "mạ").
- **Token-level F1:** define what a token is (syllable or segmented word). The same predictions score differently under each definition.
- **LLM-as-judge on Vietnamese:** validate against Vietnamese human labels (`thesis-evals-validate-evaluator`). A judge validated on English does not transfer automatically.

## 5. Datasets

Candidate Vietnamese resources. For each, verify that it exists, its license, its splits, and how to access it, before planning around it. Then record it in `lit/` and `refs/refs.bib`.
- **Machine reading comprehension / QA:** UIT-ViQuAD (verify version and access terms).
- **Legal-domain retrieval:** the Zalo AI Challenge legal text retrieval data (verify availability and license).
- **Anything newer:** search with `thesis-lit-scout` (ACL Anthology, VLSP workshop proceedings, Hugging Face datasets) rather than relying on this list.

Do not commit datasets whose license forbids redistribution. Keep split files or IDs in `data/splits/` and fetch the data by script.

## 6. What to write in the thesis

One paragraph in the experimental setup:
- the normalization form
- the tone-mark convention
- the segmenter and its version, or "none"
- the tokenizer and maximum length
- the chunking settings
- how predictions are normalized before scoring

The same paragraph answers ACL checklist C4.

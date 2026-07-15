# Assignment 04 — PDF-Based NLP Pipeline

## What's in this package
- **Assignment_04_NLP_Pipeline.ipynb** — the full, already-executed pipeline notebook
  (PDF extraction → cleaning → n-grams → Word2Vec CBOW/Skip-gram → Naive Bayes /
  Logistic Regression / K-Means → all required graphs).
- **dataset_pdfs/** — a demo 50-PDF corpus (5 categories x 10 PDFs: Technology, Sports,
  Health, Business, Education), auto-generated so the notebook runs end-to-end out of
  the box.
- **outputs/pdf_corpus_dataset.csv** — the structured dataset (file_name, category,
  raw_text, cleaned_text) required by the assignment.
- **outputs/graphs/** — all 8 required graphs, already generated:
  top_word_frequency.png, unigram_frequency.png, bigram_frequency.png,
  trigram_frequency.png, cbow_vs_skipgram.png, classification_model_comparison.png,
  confusion_matrix_best_model.png, kmeans_pca_visualization.png.
- **generate_sample_corpus.py** — the script used to create the demo PDF corpus (for
  reference only — not needed once you use your own PDFs).

## To use this with YOUR own 50 PDFs (required before submission)
1. Delete or empty the `dataset_pdfs/` folder.
2. Create one subfolder per category, e.g.:
   ```
   dataset_pdfs/Politics/*.pdf
   dataset_pdfs/Sports/*.pdf
   dataset_pdfs/Technology/*.pdf
   ...
   ```
   Each folder name becomes the class label automatically — no code changes needed.
3. Open `Assignment_04_NLP_Pipeline.ipynb` in Jupyter and run
   **Kernel → Restart & Run All**.
4. Update the short "Observation"/"Summary" markdown cells near Part A and the end of
   the notebook with commentary based on your own results (currently they describe the
   demo-corpus results).
5. Your CSV, graphs, and trained-model outputs will regenerate automatically in
   `outputs/`.

## Requirements
```
pip install gensim pypdf scikit-learn pandas matplotlib seaborn nbformat
```
(reportlab is only needed if you want to regenerate the demo corpus.)

## Notes on design choices
- **Cleaning**: lowercase → URL removal → email removal → number removal → punctuation
  removal → whitespace normalization → tokenization → stop-word removal → short-token
  removal, all via regex, matching the assignment's requirement list exactly.
- **N-grams**: bigrams/trigrams are formed by joining consecutive cleaned tokens with
  underscores (e.g. `data_science`) so both Word2Vec and TF-IDF can treat them as single
  units, satisfying "train separately on unigram, bigram, and trigram features."
- **Word2Vec**: CBOW = `sg=0`, Skip-gram = `sg=1`, trained separately on each n-gram
  version of the corpus (9 models total: 3 n-gram settings × CBOW/Skip-gram, +1 example
  comparison run).
- **Classification**: Naive Bayes and Logistic Regression trained on TF-IDF features for
  each n-gram setting (6 model runs total), evaluated with accuracy/precision/recall/F1,
  and compared in a single grouped bar chart. Confusion matrix is drawn for whichever
  (model, n-gram) combination scored the highest F1.
- **K-Means**: clustered on unigram TF-IDF vectors with k = number of true categories,
  compared to ground-truth labels via a crosstab and the Adjusted Rand Index, and
  visualized in 2D with PCA (both true-label and cluster-label views side by side for
  easy visual comparison).

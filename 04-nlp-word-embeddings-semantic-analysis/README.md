# Multi-Category NLP Lexical & Dense Vector Semantics Pipeline

Comparative Natural Language Processing pipeline evaluating sparse lexical representations against dense neural word embeddings on the **20 Newsgroups** multi-category text corpus (`comp.graphics`, `rec.sport.baseball`, `sci.space`, `talk.politics.misc`).

## Highlights
- **Text Normalization & Vocabulary Analysis**: Tokenization, stop-word removal, Porter Stemming vs. WordNet Lemmatization across **208,423 tokens** (`15,309` stemmed vocabulary terms).
- **Lexical & Sparse Representations**: WordNet synset/antonym exploration, One-Hot encoding, and **TF-IDF** document-term weighting with cosine similarity ranking.
- **Dense Neural Word Embeddings**: Custom-trained **Word2Vec (`CBOW` and `Skip-gram`)** models benchmarked against pretrained **100-D `GloVe` (`glove-wiki-gigaword-100`)** vectors with nearest-neighbor semantic analysis and **2D PCA** topic cluster projections.

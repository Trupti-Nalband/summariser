import spacy
from spacy.lang.en.stop_words import STOP_WORDS
from string import punctuation
from heapq import nlargest

def summarizer(rawdocs):
    if not rawdocs.strip():  # Prevent errors on empty input
        return "No text provided.", "", 0, 0

    stopwords = list(STOP_WORDS)
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(rawdocs)

    word_freq = {}
    for word in doc:
        if word.text.lower() not in stopwords and word.text.lower() not in punctuation:
            word_freq[word.text] = word_freq.get(word.text, 0) + 1

    if not word_freq:  # Prevent errors if all words are stopwords/punctuation
        return "Not enough valid words for summarization.", rawdocs, len(rawdocs.split()), 0

    max_freq = max(word_freq.values())

    for word in word_freq.keys():
        word_freq[word] /= max_freq

    sent_tokens = list(doc.sents)
    sent_scores = {}

    for sent in sent_tokens:
        for word in sent:
            if word.text in word_freq.keys():
                sent_scores[sent] = sent_scores.get(sent, 0) + word_freq[word.text]

    select_len = max(1, int(len(sent_tokens) * 0.3))  # Ensure at least one sentence
    summary = nlargest(select_len, sent_scores, key=sent_scores.get)
    final_summary = " ".join([sent.text for sent in summary])

    return final_summary, rawdocs, len(rawdocs.split()), len(final_summary.split())

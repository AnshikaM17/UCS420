import re

import nltk
from nltk.corpus import stopwords
from nltk.probability import FreqDist
from nltk.tokenize import sent_tokenize, word_tokenize


nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)


text = (
    "Technology is my favorite topic because it turns creative ideas into useful "
    "tools. It connects people across distances and helps us solve complex problems. "
    "I enjoy learning how artificial intelligence, computers, and mobile devices "
    "shape everyday life. Technology also encourages innovation in education, "
    "healthcare, and communication. The best inventions make life simpler while "
    "opening new possibilities for the future."
)

# Keep sentence punctuation for sentence tokenization, but remove it for word analysis.
lowercase_text = text.lower()
cleaned_text = re.sub(r"[^\w\s]", "", lowercase_text)

sentences = sent_tokenize(lowercase_text)
words_with_split = lowercase_text.split()
words_with_tokenize = word_tokenize(lowercase_text)

stop_words = set(stopwords.words("english"))
filtered_words = [
    word
    for word in words_with_tokenize
    if word.isalpha() and word not in stop_words
]
frequency_distribution = FreqDist(filtered_words)

print("Original text:\n", text)
print("\nLowercase text:\n", lowercase_text)
print("\nText after punctuation removal:\n", cleaned_text)
print("\nSentence tokens:\n", sentences)
print("\nWord tokens using split():\n", words_with_split)
print("\nWord tokens using word_tokenize():\n", words_with_tokenize)
print("\nNumber of tokens using split():", len(words_with_split))
print("Number of tokens using word_tokenize():", len(words_with_tokenize))
print("\nWords after stopword removal:\n", filtered_words)
print("\nWord frequency distribution excluding stopwords:")
for word, frequency in frequency_distribution.items():
    print(f"{word}: {frequency}")
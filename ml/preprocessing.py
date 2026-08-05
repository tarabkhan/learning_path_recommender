import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)


class TextPreprocessor:

    STOP_WORDS = set(stopwords.words("english"))

    KEEP = {
        "not",
        "no",
        "never"
    }

    DOMAIN_STOPWORDS = {
        "course",
        "learning",
        "content",
        "experience",
        "overall",
        "topic",
        "concept",
    }

    STOP_WORDS = (STOP_WORDS - KEEP) | DOMAIN_STOPWORDS

    LEMMATIZER = WordNetLemmatizer()

    @staticmethod
    def clean(text):

        text = str(text).lower()

        text = re.sub(r"http\S+", "", text)

        text = re.sub(r"[^a-z0-9+#._ -]+", " ", text)

        words = []

        for word in text.split():

            if word in TextPreprocessor.STOP_WORDS:
                continue

            word = TextPreprocessor.LEMMATIZER.lemmatize(word)

            words.append(word)

        return " ".join(words)
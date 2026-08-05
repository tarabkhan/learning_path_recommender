import os
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors


class TFIDFRetriever:

    @staticmethod
    def predict(train_path, test_path):

        train_df = pd.read_csv(train_path)
        test_df = pd.read_csv(test_path)

        vectorizer = TfidfVectorizer(
            lowercase=True,
            strip_accents="unicode",
            stop_words="english",
            binary=True,
            sublinear_tf=False,
            min_df=2,
            max_df=0.95,
            max_features=None,
            ngram_range=(1, 3),
            smooth_idf=False,
            norm="l2",
            token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9+#._-]*\b"
        )

        train_vectors = vectorizer.fit_transform(
            train_df["Clean_Reviews"]
        )

        test_vectors = vectorizer.transform(
            test_df["Clean_Reviews"]
        )

        model = NearestNeighbors(
            n_neighbors=10,
            metric="cosine",
            algorithm="brute"
        )

        model.fit(train_vectors)

        _ , indices = model.kneighbors(test_vectors)

        predictions = []

        for neighbors in indices:

            top10 = train_df.iloc[neighbors]["Index"].astype(int).tolist()

            predictions.append(str(top10))

        submission = pd.DataFrame({
            "Index": test_df["Index"],
            "Index_list": predictions
        })

        os.makedirs("outputs", exist_ok=True)

        submission.to_csv(
            "outputs/submission.csv",
            index=False
        )
        return submission
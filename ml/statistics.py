import pandas as pd


class DatasetStatistics:

    @staticmethod
    def generate(train_df, test_df):

        statistics = {

            "train_rows": len(train_df),

            "test_rows": len(test_df),

            "unique_courses": train_df["Course"].nunique(),

            "duplicate_reviews": train_df["Reviews"].duplicated().sum(),

            "missing_train": train_df.isnull().sum().sum(),

            "missing_test": test_df.isnull().sum().sum(),

            "average_review_length":

                int(train_df["Reviews"].astype(str).str.len().mean())

        }

        return statistics
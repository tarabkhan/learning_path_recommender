import pandas as pd


class DatasetValidator:
    """
    Validates train.csv and test.csv files.
    """

    TRAIN_COLUMNS = [
        "Index",
        "Reviews",
        "Course"
    ]

    TEST_COLUMNS = [
        "Index",
        "Reviews"
    ]

    @staticmethod
    def validate(train_path, test_path):
        train_df = pd.read_csv(train_path)
        test_df = pd.read_csv(test_path)

        train_ok = all(col in train_df.columns for col in DatasetValidator.TRAIN_COLUMNS)
        test_ok = all(col in test_df.columns for col in DatasetValidator.TEST_COLUMNS)

        return {
            "train_valid": train_ok,
            "test_valid": test_ok,
            "train_df": train_df,
            "test_df": test_df,
        }
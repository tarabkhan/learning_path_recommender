from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.contrib import messages
from ml.validator import DatasetValidator
from ml.statistics import DatasetStatistics
from ml.preprocessing import TextPreprocessor
from ml.tfidf import TFIDFRetriever

def home(request):
    return render(request, "home.html")

def upload_dataset(request):

    if request.method == "POST" and request.FILES:

        train_file = request.FILES.get("train_file")
        test_file = request.FILES.get("test_file")

        if train_file and test_file:

            fs = FileSystemStorage(location="media/uploads")

            if fs.exists("train.csv"):
                fs.delete("train.csv")

            if fs.exists("test.csv"):
                fs.delete("test.csv")

            fs.save("train.csv", train_file)
            fs.save("test.csv", test_file)

            train_path = "media/uploads/train.csv"
            test_path = "media/uploads/test.csv"

            result = DatasetValidator.validate(
                train_path,
                test_path
            )

            if not result["train_valid"]:
                messages.error(request, "Train dataset columns are invalid.")
                return render(request, "upload.html")

            if not result["test_valid"]:
                messages.error(request, "Test dataset columns are invalid.")
                return render(request, "upload.html")

            stats = DatasetStatistics.generate(
                result["train_df"],
                result["test_df"]
            )

            train_df = result["train_df"]
            test_df = result["test_df"]

            train_df["Clean_Reviews"] = train_df["Reviews"].apply(
                TextPreprocessor.clean
            )

            test_df["Clean_Reviews"] = test_df["Reviews"].apply(
                TextPreprocessor.clean
            )

            train_df.to_csv(
                "media/processed/train_processed.csv",
                index=False
            )

            test_df.to_csv(
                "media/processed/test_processed.csv",
                index=False
            )

            return render(
                request,
                "dashboard.html",
                {
                    "stats": stats
                }
            )

        else:

            messages.error(
                request,
                "Please select both training and testing datasets."
            )

    return render(request, "upload.html")



def models(request):

    if request.method == "POST":

        messages.info(
            request,
            "Generating TF-IDF submission..."
        )

        submission = TFIDFRetriever.predict(
            "media/processed/train_processed.csv",
            "media/processed/test_processed.csv"
        )

        messages.success(
            request,
            f"Submission generated successfully! ({len(submission)} predictions)"
        )

        return render(
            request,
            "models.html",
            {
                "rows": len(submission)
            }
        )

    return render(request, "models.html")
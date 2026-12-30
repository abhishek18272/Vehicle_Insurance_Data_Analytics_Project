"""Compare two models on training data, then score a new CSV with the winner."""

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import (
    average_precision_score, balanced_accuracy_score, make_scorer,
    mean_absolute_error, root_mean_squared_error, roc_auc_score,
)
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler


def make_models(x_train, task, categorical):
    """Prepare the same columns for a linear model and a tree model."""
    missing = set(categorical) - set(x_train.columns)
    if missing:
        raise ValueError(f"Missing categorical columns: {sorted(missing)}")

    # Some numbers are labels. For example, channel 26 isn't twice channel 13.
    cat = [i for i in x_train if i in categorical or not pd.api.types.is_numeric_dtype(x_train[i])]
    num = [i for i in x_train if i not in cat]

    # Fit these steps again inside each fold, using that fold's training rows.
    numbers = make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), StandardScaler())
    linear_inputs = ColumnTransformer([
        ("numbers", numbers, num),
        ("labels", OneHotEncoder(handle_unknown="ignore", max_categories=255), cat),
    ])

    # The trees can handle missing values directly. Mark the encoded columns
    # as categories so the model doesn't assume they have a natural order.
    labels = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=np.nan,
                            max_categories=254)
    tree_inputs = ColumnTransformer([("labels", labels, cat), ("numbers", "passthrough", num)])
    cat_positions = list(range(len(cat))) or None

    if task == "regression":
        name = "Ridge"
        linear = Ridge()
        tree = HistGradientBoostingRegressor(categorical_features=cat_positions, random_state=42)
    else:
        name = "Logistic regression"
        linear = LogisticRegression(max_iter=500)
        tree = HistGradientBoostingClassifier(categorical_features=cat_positions, random_state=42)

    return {
        name: make_pipeline(linear_inputs, linear),
        "Gradient boosting": make_pipeline(tree_inputs, tree),
    }


def compare_models(x_train, y_train, task="classification", categorical=()):
    """Use three folds to pick a model. Keep the test set out of this step."""
    if task not in ("classification", "regression"):
        raise ValueError("Choose classification or regression.")
    if x_train.empty or y_train.nunique() < 2:
        raise ValueError("Provide some features and at least two different target values.")

    if task == "regression":
        cv = KFold(n_splits=3, shuffle=True, random_state=42)
        metric = "neg_root_mean_squared_error"
        title = "RMSE"
    else:
        if y_train.value_counts().min() < 3:
            raise ValueError("Three folds need at least three training rows in each class.")
        cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
        if y_train.nunique() == 2:
            positive = sorted(y_train.unique())[1]
            metric = make_scorer(average_precision_score, response_method="predict_proba",
                                 pos_label=positive)
            title = "Average precision"
        else:
            metric = "balanced_accuracy"
            title = "Balanced accuracy"

    models = make_models(x_train, task, categorical)
    scores = {}
    for name, model in models.items():
        scores[name] = cross_val_score(model, x_train, y_train, cv=cv, scoring=metric,
                                       error_score="raise")

    results = pd.DataFrame(scores).agg(["mean", "std"]).T
    if task == "regression":
        results["mean"] *= -1  # scikit-learn returns negative RMSE
    results = results.sort_values("mean", ascending=(task == "regression"))
    results.columns = [title, "Std. dev."]
    best = models[results.index[0]]
    best.fit(x_train, y_train)
    return best, results


def train(args):
    df = pd.read_csv(args.csv, low_memory=False)
    if args.target not in df:
        raise ValueError(f"Missing target column: {args.target}")
    if df[args.target].isna().any():
        raise ValueError("Remove rows with a missing target before training.")

    x = df.drop(columns=[args.target, *args.drop])
    y = df[args.target]
    if args.task == "regression":
        y = pd.to_numeric(y)

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42,
        stratify=y if args.task == "classification" else None,
    )
    model, results = compare_models(x_train, y_train, args.task, args.categorical)
    print(results.round(4))
    print("Test results for", results.index[0])
    if args.task == "regression":
        y_pred = model.predict(x_test)
        print("MAE", round(mean_absolute_error(y_test, y_pred), 4))
        print("RMSE", round(root_mean_squared_error(y_test, y_pred), 4))
    elif len(model.classes_) == 2:
        positive = model.classes_[1]
        scores = model.predict_proba(x_test)[:, 1]
        print("Positive class", positive)
        print("Average precision", round(average_precision_score(y_test, scores, pos_label=positive), 4))
        print("ROC AUC", round(roc_auc_score(y_test, scores), 4))
    else:
        print("Balanced accuracy", round(balanced_accuracy_score(y_test, model.predict(x_test)), 4))

    # Save the fitted preprocessing steps with the same model we just tested.
    joblib.dump(model, args.output)


def read_new_rows(model, csv):
    # A shop code like "01" should stay text even if a new file only has digits.
    encoder = model[0].named_transformers_["labels"]
    text = {}
    codes = []
    if hasattr(encoder, "categories_"):
        for col, values in zip(encoder.feature_names_in_, encoder.categories_):
            if pd.api.types.is_numeric_dtype(values):
                codes.append(col)
            else:
                text[col] = str

    df = pd.read_csv(csv, dtype=text, low_memory=False)
    missing = set(model.feature_names_in_) - set(df.columns)
    if missing:
        raise ValueError(f"Missing input columns: {sorted(missing)}")
    for col in codes:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df[model.feature_names_in_]


def predict(args):
    model = joblib.load(args.model)
    binary = hasattr(model, "classes_") and len(model.classes_) == 2
    if args.top_percent is not None:
        if not binary or not 0 < args.top_percent <= 100:
            raise ValueError("Use --top-percent between 0 and 100 with a two-class model.")

    x = read_new_rows(model, args.csv)
    # Keep the original text of customer IDs, including leading zeros.
    result = pd.read_csv(args.csv, dtype=str, keep_default_na=False)
    if "prediction" in result or (binary and "probability" in result):
        raise ValueError("Rename existing prediction or probability columns before scoring.")
    result["prediction"] = model.predict(x)
    if binary:
        result["probability"] = model.predict_proba(x)[:, 1]
        print("Probability is for", model.classes_[1])
        if args.top_percent is not None:
            n = max(1, int(len(result) * args.top_percent / 100))
            result = result.nlargest(n, "probability")
    result.to_csv(args.output, index=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    fit = commands.add_parser("train", help="Train and test on a labelled CSV")
    fit.add_argument("csv", type=Path)
    fit.add_argument("--target", required=True, help="Column to predict")
    fit.add_argument("--task", choices=["classification", "regression"], required=True)
    fit.add_argument("--drop", nargs="+", default=[], help="Columns to leave out, such as IDs")
    fit.add_argument("--categorical", nargs="+", default=[], help="Numeric codes to treat as labels")
    fit.add_argument("--output", type=Path, default=Path("model.joblib"))
    fit.set_defaults(run=train)

    score = commands.add_parser("predict", help="Score new rows with your own saved model")
    score.add_argument("model", type=Path)
    score.add_argument("csv", type=Path)
    score.add_argument("--output", type=Path, default=Path("predictions.csv"))
    score.add_argument("--top-percent", type=float, help="Keep only the highest scoring percentage")
    score.set_defaults(run=predict)
    args = parser.parse_args()
    inputs = [args.csv] if args.run == train else [args.csv, args.model]
    if args.output.resolve() in [path.resolve() for path in inputs]:
        parser.error("Choose a different file for the output.")
    try:
        args.run(args)
    except (KeyError, ValueError, OSError) as error:
        parser.error(str(error))
    print("Saved", args.output)


if __name__ == "__main__":
    main()

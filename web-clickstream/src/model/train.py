"""Trains a small model: how likely is a visitor to buy?"""

import argparse

import mlflow
from pyspark.sql import SparkSession
from sklearn.linear_model import LogisticRegression

from features import visit_features

parser = argparse.ArgumentParser()
parser.add_argument("--schema", required=True)
parser.add_argument("--experiment-id", required=True)
args = parser.parse_args()

spark = SparkSession.builder.getOrCreate()
rows = visit_features(spark, args.schema)

mlflow.set_experiment(experiment_id=args.experiment_id)
with mlflow.start_run(run_name="conversion"):
    model = LogisticRegression().fit(rows[["pages", "visits"]], rows["bought"])
    accuracy = model.score(rows[["pages", "visits"]], rows["bought"])
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("visitors", len(rows))

print(f"{len(rows)} visitors, accuracy {accuracy:.2f}")

import argparse
from pyspark.sql import SparkSession
from src.pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(description="SkyPoints distributed ETL")
    parser.add_argument("--profile-file", default="sample_data/member_profile.psv")
    parser.add_argument("--redemption-file", default="sample_data/redemptions.json")
    parser.add_argument("--output-dir", default="output")
    parser.add_argument("--as-of-date", default="YYYY-MM-DD")
    parser.add_argument("--dob-format", default="MMddyyyy")
    args = parser.parse_args()

    spark = (SparkSession.builder
             .appName("SkyPointsDataEngineering")
             .getOrCreate())
    try:
        run_pipeline(
            spark, args.profile_file, args.redemption_file,
            args.output_dir, args.as_of_date, args.dob_format
        )
    finally:
        spark.stop()

if __name__ == "__main__":
    main()
from pyspark.sql import SparkSession

def run_pipeline(
    spark: SparkSession,
    profile_path: str,
    redemption_path: str,
    output_dir: str,
    as_of_date: str,
    dob_format: str = "MMddyyyy",
) -> None:
    pass
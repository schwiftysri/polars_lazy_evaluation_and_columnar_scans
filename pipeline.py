import polars as pl

def inspect_lazy_pipeline():
    dataset_path = "large_dataset.csv"

    print("Building lazy evaluation pipeline...")

    # 1. Lazy Scan: Reads metadata only, creates a LazyFrame (no data loaded yet!)
    lazy_query = (
        pl.scan_csv(dataset_path)
        .filter(pl.col("id") > 50)          # Predicate pushdown target
        .select(["category", "id", "value"]) # Projection pushdown target
        .group_by("category")
        .agg([
            pl.col("id").mean().alias("mean_numeric"),
            pl.col("value").sum().alias("total_value"),
            pl.count().alias("record_count")
        ])
        .sort("total_value", descending=True)
    )

    # 2. Inspect the Optimized Query Plan
    print("\n--- Optimized Query Plan ---")
    print(lazy_query.explain())

if __name__ == "__main__":
    inspect_lazy_pipeline()
-- テーブル作成
spark.sql("""
CREATE DATABASE IF NOT EXISTS default;
""").show(n=100, truncate=False)


spark.sql("""
CREATE TABLE default.sample_table (
  id INT,
  name STRING
) USING iceberg;
""").show(n=100, truncate=False)
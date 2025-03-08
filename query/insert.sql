spark.sql("""
insert into default.sample_table (
  id,
  name
) values (
1,
"hoge"
);
""").show(n=100, truncate=False)
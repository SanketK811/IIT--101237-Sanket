import pandas as pd
import pandasql as ps
books_df = pd.read_csv("emp_hdr.csv")
print(books_df)

while True:
    # sql = "SELECT * FROM books ORDER BY price DESC"
    sql = input("\nsql> ")
    if sql == "exit":
        break
    result = ps.sqldf(sql, {"emp": books_df})
    print(result)
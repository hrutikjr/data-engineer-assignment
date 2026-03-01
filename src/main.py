from sql_solution import run_sql_solution
from pandas_solution import run_pandas_solution


def main():
    db_path = "data/database.db"

    sql_output = "output/output_sql.csv"
    pandas_output = "output/output_pandas.csv"

    print("Running SQL solution...")
    run_sql_solution(db_path, sql_output)

    print("Running Pandas solution...")
    run_pandas_solution(db_path, pandas_output)

    print("Process completed.")


if __name__ == "__main__":
    main()

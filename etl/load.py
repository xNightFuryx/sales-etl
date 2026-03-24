import pyodbc
from sqlalchemy import create_engine

def load(df, server, database):
    # Update 'YOUR_SERVER_NAME' to match your SQL Server instance
    # Common names: localhost, .\SQLEXPRESS, localhost\SQLEXPRESS
    connection_string = (
    f"mssql+pyodbc://FURY\\SQLEXPRESS/test"
    f"?driver=ODBC+Driver+17+for+SQL+Server"
    f"&trusted_connection=yes")
    
    engine = create_engine(connection_string)
    
    # Load cleaned data into SQL Server table
    df.to_sql("sales", engine, if_exists="replace", index=False)
    
    # Run summary query
    with engine.connect() as conn:
        from sqlalchemy import text
        result = conn.execute(text("""
            SELECT region, COUNT(*) as orders, SUM(total_sale) as revenue
            FROM sales
            GROUP BY region
            ORDER BY revenue DESC
        """))
        
        print("\n[Load] Revenue summary by region:")
        print(f"{'Region':<10} {'Orders':<10} {'Revenue (₹)'}")
        print("-" * 35)
        for row in result:
            print(f"{row[0]:<10} {row[1]:<10} {row[2]:,.0f}")
    
    print(f"\n[Load] Data saved to {database} on {server}")
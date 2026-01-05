# test_updated.py
import snowflake.connector

print(f"Snowflake connector version: {snowflake.connector.__version__}")

try:
    conn = snowflake.connector.connect(
    account = "XLUOUBD-ZV62553",
    user = "JAYAGHERA",
    password = "Jaycubegle05@",
    role = "ACCOUNTADMIN",
    warehouse = "COMPUTE_WH",
    database = "POC_DB",
    schema = "RAW"
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Failed: {e}")
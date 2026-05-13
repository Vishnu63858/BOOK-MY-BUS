# import pyodbc
# import pandas as pd

# # LOAD CSV
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_apsrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_bsrrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_cturtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_hrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_jksrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_klrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_ktcl_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_nbstc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_pepsu_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_rsrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_sbstc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\df_upsrtc_buses.csv"
# file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\final_busdetails_df.csv"

# final_df = pd.read_csv(file_path)

# # CLEAN DATA
# final_df['Star_Rating'] = pd.to_numeric(final_df['Star_Rating'], errors='coerce').fillna(0)
# final_df['Price'] = pd.to_numeric(final_df['Price'], errors='coerce').fillna(0)
# final_df['Seats_available'] = pd.to_numeric(final_df['Seats_available'], errors='coerce').fillna(0)

# data = final_df.values.tolist()

# # CONNECT DB
# conn = pyodbc.connect(
#     "DRIVER={ODBC Driver 17 for SQL Server};"
#     "SERVER=DESKTOP-1I3UNQC;"
#     "DATABASE=RED_BUS_PROJECT;"
#     "Trusted_Connection=yes;"
# )

# cursor = conn.cursor()

# # INSERT QUERY
# insert_query = '''
# INSERT INTO Bus_Details(
# Route_Name, Route_Link, Bus_Name, Bus_Type,
# Departing_Time, Duration, Reaching_Time,
# Star_Rating, Price, Seats_available
# )
# VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
# '''

# # BATCH INSERT
# batch_size = 1000

# for i in range(0, len(data), batch_size):
#     batch = data[i:i+batch_size]
#     cursor.executemany(insert_query, batch)
#     conn.commit()

# print("✅ Data inserted successfully!")

# conn.close()



import pyodbc
import pandas as pd

# LOAD CSV
file_path = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files\final_busdetails_df.csv"
df = pd.read_csv(file_path)

# CLEAN DATA (VERY IMPORTANT)

df.columns = df.columns.str.strip()

df['Star_Rating'] = pd.to_numeric(df['Star_Rating'], errors='coerce')
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df['Seats_available'] = pd.to_numeric(df['Seats_available'], errors='coerce')

# REMOVE BAD ROWS (THIS FIXES YOUR ERROR)
df = df.dropna(subset=['Price', 'Star_Rating', 'Seats_available'])

# OPTIONAL: fill remaining NaN safely
df['Star_Rating'] = df['Star_Rating'].fillna(0)
df['Price'] = df['Price'].fillna(0)
df['Seats_available'] = df['Seats_available'].fillna(0)

# SELECT DATA
data = df[
    [
        'Route_name',
        'Route_link',
        'Bus_Name',
        'Bus_Type',
        'Departing_Time',
        'Duration',
        'Reaching_Time',
        'Star_Rating',
        'Price',
        'Seats_available'
    ]
].values.tolist()

# CONNECT SQL SERVER
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-1I3UNQC;"
    "DATABASE=RED_BUS_PROJECT;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

insert_query = """
INSERT INTO Bus_Details (
    Route_Name,
    Route_Link,
    Bus_Name,
    Bus_Type,
    Departing_Time,
    Duration,
    Reaching_Time,
    Star_Rating,
    Price,
    Seats_available
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

try:
    cursor.executemany(insert_query, data)
    conn.commit()
    print("✅ Data inserted successfully!")

except Exception as e:
    print("❌ Error:", e)

finally:
    cursor.close()
    conn.close()
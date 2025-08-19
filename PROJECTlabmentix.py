import os
import json
import mysql.connector

# # --- CONFIG ---
# DATA_DIR = r"C:\Users\Manan\pulse\data\aggregated\user\country\india"
# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",
#     "password": "AIR13712",
#     "database": "phonepe_pulse"
# }

# # --- CONNECT TO MYSQL ---
# conn = mysql.connector.connect(**DB_CONFIG)
# cursor = conn.cursor()

# # --- TRAVERSE YEAR AND QUARTERS ---
# for year in os.listdir(DATA_DIR):
#     year_path = os.path.join(DATA_DIR, year)
#     if not os.path.isdir(year_path):
#         continue

#     for file in os.listdir(year_path):
#         if not file.endswith(".json"):
#             continue

#         quarter = int(file.replace(".json", ""))
#         file_path = os.path.join(year_path, file)

#         with open(file_path, "r", encoding="utf-8") as f:
#             try:
#                 data = json.load(f)
#             except json.JSONDecodeError as e:
#                 print(f"❌ Error reading {file_path}: {e}")
#                 continue

#         # Extract common fields
#         registered_users = data["data"]["aggregated"]["registeredUsers"]
#         app_opens = data["data"]["aggregated"]["appOpens"]
#         timestamp = data["responseTimestamp"]

#         # State name comes from a directory above the year — you can hardcode if all files are for "India"
#         state = "India"

#         # Insert into MySQL
#         cursor.execute("""
#             INSERT INTO aggregated_user (state, year, quarter, registered_users, app_opens, response_timestamp)
#             VALUES (%s, %s, %s, %s, %s, %s)
#         """, (state, int(year), quarter, registered_users, app_opens, timestamp))

#         print(f"✅ Inserted: {year} Q{quarter} — Registered: {registered_users}")

# # --- FINALIZE ---
# conn.commit()
# cursor.close()
# conn.close()
# print("✅ All data inserted into aggregated_user table.")








# --- CONFIG ---
# DATA_DIR = r"C:\Users\Manan\pulse\data\aggregated\transaction\country\india"
# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",
#     "password": "AIR13712",
#     "database": "phonepe_pulse"
# }

# # --- CONNECT TO MYSQL ---
# conn = mysql.connector.connect(**DB_CONFIG)
# cursor = conn.cursor()

# # --- TRAVERSE YEAR AND QUARTER FILES ---
# for year in os.listdir(DATA_DIR):
#     year_path = os.path.join(DATA_DIR, year)
#     if not os.path.isdir(year_path):
#         continue

#     for file in os.listdir(year_path):
#         if not file.endswith(".json"):
#             continue

#         quarter = int(file.replace(".json", ""))
#         file_path = os.path.join(year_path, file)

#         with open(file_path, "r", encoding="utf-8") as f:
#             try:
#                 data = json.load(f)
#             except json.JSONDecodeError as e:
#                 print(f"❌ Error in {file_path}: {e}")
#                 continue

#         timestamp = data["responseTimestamp"]
#         state = "India"  # adjust if using state-level structure

#         transaction_data = data["data"].get("transactionData", [])
#         for txn in transaction_data:
#             txn_type = txn["name"]
#             for instrument in txn.get("paymentInstruments", []):
#                 count = instrument["count"]
#                 amount = instrument["amount"]

#                 # Insert into DB
#                 cursor.execute("""
#                     INSERT INTO aggregated_transaction (state, year, quarter, transaction_type, count, amount, response_timestamp)
#                     VALUES (%s, %s, %s, %s, %s, %s, %s)
#                 """, (state, int(year), quarter, txn_type, count, amount, timestamp))

#                 print(f"✅ Inserted {txn_type} for {year} Q{quarter}")

# # --- FINALIZE ---
# conn.commit()
# cursor.close()
# conn.close()
# print("✅ All transaction data inserted.")











# --- CONFIG ---
# DATA_DIR = r"C:\Users\Manan\pulse\data\aggregated\insurance\country\india"
# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",
#     "password": "AIR13712",
#     "database": "phonepe_pulse"
# }

# # --- CONNECT TO MYSQL ---
# conn = mysql.connector.connect(**DB_CONFIG)
# cursor = conn.cursor()

# # --- TRAVERSE YEAR AND QUARTER FILES ---
# for year in os.listdir(DATA_DIR):
#     year_path = os.path.join(DATA_DIR, year)
#     if not os.path.isdir(year_path):
#         continue

#     for file in os.listdir(year_path):
#         if not file.endswith(".json"):
#             continue

#         quarter = int(file.replace(".json", ""))
#         file_path = os.path.join(year_path, file)

#         with open(file_path, "r", encoding="utf-8") as f:
#             try:
#                 data = json.load(f)
#             except json.JSONDecodeError as e:
#                 print(f"❌ Error in {file_path}: {e}")
#                 continue

#         timestamp = data["responseTimestamp"]
#         state = "India"  # Or adjust based on the actual dataset

#         transaction_data = data["data"].get("transactionData", [])
#         for txn in transaction_data:
#             insurance_type = txn["name"]
#             for instrument in txn.get("paymentInstruments", []):
#                 count = instrument["count"]
#                 amount = instrument["amount"]

#                 # Insert into DB
#                 cursor.execute("""
#                     INSERT INTO aggregated_insurance
#                     (state, year, quarter, insurance_type, count, amount, response_timestamp)
#                     VALUES (%s, %s, %s, %s, %s, %s, %s)
#                 """, (state, int(year), quarter, insurance_type, count, amount, timestamp))

#                 print(f"✅ Inserted {insurance_type} - {year} Q{quarter}")

# # --- FINALIZE ---
# conn.commit()
# cursor.close()
# conn.close()
# print("✅ All insurance data inserted.")









# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",
#     "password": "AIR13712",
#     "database": "phonepe_pulse"
# }

# def extract_and_insert_map(path, table, is_user=False):
#     conn = mysql.connector.connect(**DB_CONFIG)
#     cursor = conn.cursor()

#     for year in os.listdir(path):
#         year_path = os.path.join(path, year)
#         for file in os.listdir(year_path):
#             if not file.endswith(".json"):
#                 continue
#             quarter = int(file.replace(".json", ""))
#             filepath = os.path.join(year_path, file)

#             with open(filepath, "r", encoding="utf-8") as f:
#                 try:
#                     data = json.load(f)
#                 except Exception as e:
#                     print(f"❌ Error reading {filepath}: {e}")
#                     continue

#             timestamp = data.get("responseTimestamp", 0)
#             state = "India"

#             # ✅ Use hoverDataList now
#             hover_list = data.get("data", {}).get("hoverDataList", [])
#             if not hover_list:
#                 print(f"⚠️ No hoverDataList in: {filepath}")
#                 continue

#             for entry in hover_list:
#                 district = entry.get("name", "unknown")
#                 metrics = entry.get("metric", [])
#                 if not metrics:
#                     continue

#                 if is_user:
#                     print(f"⚠️ Unexpected hoverDataList format for user data. Skipping: {filepath}")
#                     continue
#                 else:
#                     count = metrics[0].get("count", 0)
#                     amount = metrics[0].get("amount", 0.0)
#                     cursor.execute(f"""
#                         INSERT INTO {table} (state, district, year, quarter, count, amount, response_timestamp)
#                         VALUES (%s, %s, %s, %s, %s, %s, %s)
#                     """, (state, district, int(year), quarter, count, amount, timestamp))

#     conn.commit()
#     cursor.close()
#     conn.close()
#     print(f"✅ Loaded: {table}")



# def extract_and_insert_top(path, table, value_keys, type_field=None):
#     conn = mysql.connector.connect(**DB_CONFIG)
#     cursor = conn.cursor()
#     for year in os.listdir(path):
#         year_path = os.path.join(path, year)
#         for file in os.listdir(year_path):
#             if not file.endswith(".json"):
#                 continue
#             quarter = int(file.replace(".json", ""))
#             filepath = os.path.join(year_path, file)
#             with open(filepath, "r", encoding="utf-8") as f:
#                 data = json.load(f)
#             timestamp = data["responseTimestamp"]
#             state = "India"
#             for entry in data["data"].get("districts", []):
#                 district = entry.get("name", "unknown")
#                 values = [entry.get(key, 0) for key in value_keys]

#                 if type_field:
#                     txn_type = entry.get(type_field, "TOTAL")
#                     cursor.execute(f"""
#                     INSERT INTO {table} (state, district, year, quarter, {type_field}, count, amount, response_timestamp)
#                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
#                     """, (state, district, int(year), quarter, txn_type, *values, timestamp))
#                 else:
#                     cursor.execute(f"""
#                     INSERT INTO {table} (state, district, year, quarter, registered_users, response_timestamp)
#                     VALUES (%s, %s, %s, %s, %s, %s)
#                     """, (state, district, int(year), quarter, values[0], timestamp))

#     conn.commit()
#     cursor.close()
#     conn.close()
#     print(f"✅ {table} data loaded.")

# # --- Paths (replace with actual paths on your machine) ---
# MAP_USER_PATH = r"C:\Users\Manan\pulse\data\map\user\hover\country\india"
# MAP_TRANSACTION_PATH = r"C:\Users\Manan\pulse\data\map\transaction\hover\country\india"
# MAP_INSURANCE_PATH = r"C:\Users\Manan\pulse\data\map\insurance\hover\country\india"
# TOP_USER_PATH = r"C:\Users\Manan\pulse\data\top\user\country\india"
# TOP_TRANSACTION_PATH = r"C:\Users\Manan\pulse\data\top\transaction\country\india"
# TOP_INSURANCE_PATH = r"C:\Users\Manan\pulse\data\top\insurance\country\india"

# # --- Load All 6 Tables ---
# # extract_and_insert_map(MAP_USER_PATH, "map_user", is_user=True)
# # extract_and_insert_map(MAP_TRANSACTION_PATH, "map_transaction", is_user=False)
# # extract_and_insert_map(MAP_INSURANCE_PATH, "map_insurance", is_user=False)

# extract_and_insert_top(TOP_USER_PATH, "top_user", ["registeredUsers"])
# extract_and_insert_top(TOP_TRANSACTION_PATH, "top_transaction", ["count", "amount"], "transaction_type")
# extract_and_insert_top(TOP_INSURANCE_PATH, "top_insurance", ["count", "amount"], "insurance_type")




# DEVICE_PATH = r"C:\Users\Manan\pulse\data\aggregated\user\country\india"

# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="AIR13712",
#     database="phonepe_pulse"
# )
# cursor = conn.cursor()

# for year in os.listdir(DEVICE_PATH):
#     year_path = os.path.join(DEVICE_PATH, year)
#     if os.path.isdir(year_path):
#         for quarter_file in os.listdir(year_path):
#             if quarter_file.endswith(".json"):
#                 quarter = int(quarter_file.split(".")[0])
#                 file_path = os.path.join(year_path, quarter_file)
#                 with open(file_path, "r") as f:
#                     data = json.load(f)
#                     devices = data.get("data", {}).get("usersByDevice")

#                     if devices and isinstance(devices, list):
#                         for device in devices:
#                             brand = device.get("brand")
#                             count = device.get("count")
#                             percentage = device.get("percentage")
#                             cursor.execute("""
#                             INSERT INTO device_usage (year, quarter, brand, count, percentage)
#                             VALUES (%s, %s, %s, %s, %s)
#                             """, (int(year), quarter, brand, count, percentage))
#                     else:
#                         print(f"No device data in file: {file_path}")


# conn.commit()
# conn.close()








# TRANSACTION_PATH = r"C:\Users\Manan\pulse\data\aggregated\transaction\country\india\state"

# # Connect to MySQL
# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="AIR13712",
#     database="phonepe_pulse"
# )
# cursor = conn.cursor()

# inserted = 0
# failed = []

# for state in os.listdir(TRANSACTION_PATH):
#     state_path = os.path.join(TRANSACTION_PATH, state)
#     if not os.path.isdir(state_path): continue

#     for year in os.listdir(state_path):
#         year_path = os.path.join(state_path, year)
#         if not os.path.isdir(year_path): continue

#         for file in os.listdir(year_path):
#             if not file.endswith(".json"): continue

#             quarter = int(file.split(".")[0])
#             file_path = os.path.join(year_path, file)

#             try:
#                 with open(file_path, "r") as f:
#                     data = json.load(f)

#                 txns = data.get("data", {}).get("transactionData", [])
#                 for txn in txns:
#                     name = txn.get("name")  # e.g. Recharge, Merchant, etc.
#                     for instrument in txn.get("paymentInstruments", []):
#                         if instrument.get("type") == "TOTAL":
#                             count = instrument.get("count")
#                             amount = instrument.get("amount")
#                             if count is not None and amount is not None:
#                                 cursor.execute("""
#                                     INSERT INTO aggregated_transaction (year, quarter, state, name, count, amount)
#                                     VALUES (%s, %s, %s, %s, %s, %s)
#                                 """, (int(year), quarter, state, name, count, amount))
#                                 inserted += 1

#             except Exception as e:
#                 print(f"❌ Error in {file_path}: {e}")
#                 failed.append(file_path)

# conn.commit()
# conn.close()

# print(f"\n✅ Inserted {inserted} records.")
# if failed:
#     print(f"⚠️ Failed files: {len(failed)}")




INSURANCE_PATH = r"C:\Users\Manan\pulse\data\aggregated\insurance\country\india\state"

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="AIR13712",
    database="phonepe_pulse"
)
cursor = conn.cursor()

inserted = 0
failed = []

for state in os.listdir(INSURANCE_PATH):
    state_path = os.path.join(INSURANCE_PATH, state)
    if not os.path.isdir(state_path): continue

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)
        if not os.path.isdir(year_path): continue

        for file in os.listdir(year_path):
            if not file.endswith(".json"): continue

            quarter = int(file.split(".")[0])
            file_path = os.path.join(year_path, file)

            try:
                with open(file_path, "r") as f:
                    data = json.load(f)

                txns = data.get("data", {}).get("transactionData", [])
                for txn in txns:
                    name = txn.get("name")  # Should always be "Insurance"
                    for instrument in txn.get("paymentInstruments", []):
                        if instrument.get("type") == "TOTAL":
                            count = instrument.get("count")
                            amount = instrument.get("amount")
                            if count is not None and amount is not None:
                                cursor.execute("""
                                    INSERT INTO aggregated_insurance (year, quarter, state, name, count, amount)
                                    VALUES (%s, %s, %s, %s, %s, %s)
                                """, (int(year), quarter, state, name, count, amount))
                                inserted += 1

            except Exception as e:
                print(f"❌ Error in {file_path}: {e}")
                failed.append(file_path)

conn.commit()
conn.close()

print(f"\n✅ Inserted {inserted} insurance records.")
if failed:
    print(f"⚠️ Failed files: {len(failed)}")

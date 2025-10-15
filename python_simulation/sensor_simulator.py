import mysql.connector
import random
import time
from datetime import datetime

# Connect to MySQL
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Advik@1908",
    database="garbage_system"
)
cur = con.cursor()

bins = ["Bin_01", "Bin_02", "Bin_03"]
locations = ["Sector 7A", "Sector 9B", "Sector 11C"]

def get_status(moisture):
    return "Wet Waste" if moisture > 50 else "Dry Waste"

try:
    while True:
        for i, bin_id in enumerate(bins):
            waste_level = random.randint(30, 95)
            moisture = random.randint(10, 90)
            temperature = round(random.uniform(25, 35), 1)
            status = get_status(moisture)
            timestamp = datetime.now()

            cur.execute("""
                INSERT INTO waste_data (bin_id, location, waste_level, moisture, temperature, status, timestamp)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (bin_id, locations[i], waste_level, moisture, temperature, status, timestamp))

            con.commit()
            print(f"[{timestamp}] {bin_id} -> {status} (Level: {waste_level}%, Moisture: {moisture}%)")

        time.sleep(5)

except KeyboardInterrupt:
    print("Simulation stopped.")
    con.close()

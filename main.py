import requests
import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

# --- CONFIGURATION ---
API_KEY = os.getenv("OPENWEATHER_API_KEY") 
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
TARGET_CITIES = ["Pune", "Mumbai", "Delhi", "Bangalore", "Chennai"]

def extract_data():
    master_list = []
    print("ENGINE IGNITED: Extracting Weather Data...")
    
    for city in TARGET_CITIES:
        # Added &units=metric to automatically convert Kelvin to Celsius on the server side
        final_url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(final_url)
        
        if response.status_code == 200:
            data = response.json()
            master_list.append(data)
            print(f"Payload secured for: {city}")
        else:
            print(f"API CRASHED for {city}: {response.status_code}")
            
    if not master_list:
        print("BOX IS EMPTY. ENGINE STOPPED.")
        
    return master_list

def transform_data(weather_list):
    clean_list = []
    print("INITIATING TRANSFORMATION...")
    
    for city_data in weather_list:
        clean_list.append({
            'City_ID': city_data.get('id'),
            'City_Name': city_data.get('name'),
            'Temperature_C': city_data['main'].get('temp'),
            'Humidity': city_data['main'].get('humidity'),
            'Weather_Type': city_data['weather'][0].get('main')
        })
        
    df = pd.DataFrame(clean_list)
    
    df = df.fillna({
        'City_Name': 'Unknown',
        'Temperature_C': 0.0,
        'Humidity': 0,
        'Weather_Type': 'Unknown'
    })
    
    df.to_csv("WEATHER_BACKUP.csv", index=False, float_format="%.2f")
    print("BACKUP HAS BEEN CREATED SUCCESSFULLY")
    return df

def load_data(df):
    print("CONNECTING TO VAULT...")
    db_conn = mysql.connector.connect(
        host = os.getenv('DB_HOST'),
        user = os.getenv('DB_USER'),
        password = os.getenv('DB_PASS')
    )
    cursor = db_conn.cursor()
    
    cursor.execute("CREATE DATABASE IF NOT EXISTS Global_Weather")
    print("DATABASE CONFIRMED")
    
    cursor.execute("USE Global_Weather")
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS Live_Metrics(
        City_ID INT PRIMARY KEY,
        City_Name VARCHAR(255),
        Temperature_C FLOAT,
        Humidity INT,
        Weather_Type VARCHAR(100)
    )""")
    print("TABLE CONFIRMED")
    
    cursor.execute("TRUNCATE TABLE Live_Metrics")
    
    records = [tuple(row) for row in df.to_numpy()]
    insert_query = "INSERT INTO Live_Metrics(City_ID, City_Name, Temperature_C, Humidity, Weather_Type) VALUES (%s,%s,%s,%s,%s)"
    
    cursor.executemany(insert_query, records)
    db_conn.commit()
    
    cursor.close()
    db_conn.close()
    print("DATA LOADED AND CONNECTION CLOSED")

def run_pipeline():
    try:
        raw_data = extract_data()
        if raw_data:
            clean_df = transform_data(raw_data)
            load_data(clean_df)
            print("PIPELINE SUCCESSFULLY EXECUTED")
        else:
            print("PIPELINE HALTED: No data extracted.")
    except Exception as e:
        print(f"PIPELINE CRASHED: {e}")

if __name__ == '__main__':
    run_pipeline()
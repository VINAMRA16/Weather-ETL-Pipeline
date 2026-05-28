# 🌤️ Global Weather ETL Pipeline: Enterprise Data Architecture

## 🚀 Executive Summary
An automated, fault-tolerant Extract, Transform, Load (ETL) pipeline designed to harvest live meteorological data, sanitize unstructured payloads, and maintain a highly normalized relational database. Engineered for resilience, this system features built-in API error handling, data type enforcement, and automated SQL injection formatting.

## 🏗️ System Architecture
The pipeline operates in three distinct, modular phases:
1. **Extraction (E):** Interrogates the OpenWeather REST API using resilient HTTP GET requests across multiple geographic target zones.
2. **Transformation (T):** Utilizes Python's Pandas library for vectorized data sanitization, null-value handling, and metric standardization (Kelvin to Celsius).
3. **Load (L):** Establishes a secure connection to a MySQL vault, enforces database schema rules, and executes bulk `INSERT` operations using parameterized queries to guarantee data integrity.

## 💻 Tech Stack
* **Language:** Python 3.10+
* **Data Manipulation:** `pandas`, `numpy`
* **API Integration:** `requests`, RESTful Architecture
* **Database Engine:** MySQL (`mysql-connector-python`)
* **Security:** `python-dotenv` (Environment Variable Encryption)

## 🗄️ Database Schema
The data is loaded into a structured `Global_Weather` database using the following table architecture:

| Column Name     | Data Type    | Constraints               | Description                          |
|-----------------|--------------|---------------------------|--------------------------------------|
| `City_ID`       | INT          | PRIMARY KEY               | Unique identifier from OpenWeather   |
| `City_Name`     | VARCHAR(255) | NOT NULL                  | Target city name                     |
| `Temperature_C` | FLOAT        | Default: 0.0              | Current temperature in Celsius       |
| `Humidity`      | INT          | Default: 0                | Humidity percentage                  |
| `Weather_Type`  | VARCHAR(100) | Default: 'Unknown'        | Categorical weather condition        |

## ⚙️ Local Deployment & Execution

### 1. Prerequisites
Ensure you have Python 3.x and MySQL Server installed and running on your local machine.

### 2. Clone the Repository
```bash
git clone [https://github.com/YourUsername/Weather-ETL-Pipeline.git](https://github.com/YourUsername/Weather-ETL-Pipeline.git)
cd Weather-ETL-Pipeline
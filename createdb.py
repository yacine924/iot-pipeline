import sqlite3
# Supprime l'ancienne DB pour appliquer les nouveaux changements
import os
if os.path.exists('sensor_data.db'): os.remove('sensor_data.db')

conn = sqlite3.connect('sensor_data.db')

conn.execute('''CREATE TABLE SENSORTYPE
 (SENSOR_TYPE_ID INTEGER PRIMARY KEY,
  SENSOR_TYPE TEXT NOT NULL,
  UNIT TEXT NOT NULL)''')

# La table SENSOR ne contient plus le FOREIGN_ID
conn.execute('''CREATE TABLE SENSOR
  (SENSOR_ID INTEGER PRIMARY KEY,
   LATITUDE REAL NOT NULL,
   LONGITUDE REAL NOT NULL)''')

# La table MEASUREMENTS contient maintenant le TYPE_ID
conn.execute('''CREATE TABLE MEASUREMENTS
  (MEASUREMENT_ID INTEGER PRIMARY KEY,
   SENSOR_ID INTEGER,
   TYPE_ID INTEGER, 
   TIMESTAMP TEXT NOT NULL,
   VALUE REAL NOT NULL,
   FOREIGN KEY(SENSOR_ID) REFERENCES SENSOR(SENSOR_ID),
   FOREIGN KEY(TYPE_ID) REFERENCES SENSORTYPE(SENSOR_TYPE_ID))''')

conn.execute("INSERT INTO SENSORTYPE VALUES (1, 'Temperature', '°C')")
conn.execute("INSERT INTO SENSORTYPE VALUES (2, 'Pressure', 'hPa')")
conn.execute("INSERT INTO SENSORTYPE VALUES (3, 'Air Quality', 'PM10')")
conn.execute("INSERT INTO SENSORTYPE VALUES (4, 'CO2', 'ppm')")

conn.commit()
conn.close()
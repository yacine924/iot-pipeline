import random
import time
import urllib.request
import urllib.parse

BASE_URL = "http://127.0.0.1:8080/store?"

sensors = [
    {"id": 1, "lat": 46.52, "lon": 6.63},
    {"id": 2, "lat": 65.33, "lon": 25.80},
    {"id": 3, "lat": 30.17, "lon": 35.44}
]

while True:
    for sensor in sensors:
        
        # Génération des valeurs
        temperature = random.uniform(-10, 35)      # °C
        pressure = random.uniform(980, 1050)       # hPa
        air_quality = random.uniform(0, 100)       # PM10
        co2 = random.uniform(350, 1000)            # ppm

        measurements = [
            (1, temperature),   # Temperature
            (2, pressure),      # Pressure
            (3, air_quality),   # Air Quality
            (4, co2)            # CO2
        ]

        for type_id, value in measurements:

            params = {
                "SENSOR_ID": sensor["id"],
                "FOREIGN_ID": type_id,
                "LATITUDE": sensor["lat"],
                "LONGITUDE": sensor["lon"],
                "VALUE": round(value, 2)
            }

            url = BASE_URL + urllib.parse.urlencode(params)

            try:
                urllib.request.urlopen(url)
                print(f"Sensor {sensor['id']} | Type {type_id} | Value {value:.2f}")
            except Exception as e:
                print("Error:", e)

    time.sleep(1)
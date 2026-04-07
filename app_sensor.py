from flask import Flask, request, Response
import sqlite3
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/store")
def store():
    try:
        date_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        
        # Récupération des paramètres
        sid  = request.args.get('SENSOR_ID')
        tid  = request.args.get('FOREIGN_ID') # C'est le type de la mesure
        lat  = request.args.get('LATITUDE')
        lon  = request.args.get('LONGITUDE')
        val  = request.args.get('VALUE')

        conn = sqlite3.connect('sensor_data.db')
        
        # A. On crée le capteur s'il n'existe pas (sans type fixe)
        conn.execute('''
            INSERT OR IGNORE INTO SENSOR (SENSOR_ID, LATITUDE, LONGITUDE)
            VALUES (?, ?, ?)
        ''', (sid, lat, lon))
        
        # B. On insère la mesure avec son propre type (tid)
        conn.execute('''
            INSERT INTO MEASUREMENTS (SENSOR_ID, TYPE_ID, TIMESTAMP, VALUE)
            VALUES (?, ?, ?, ?)
        ''', (sid, tid, date_time, val))
        
        conn.commit()
        conn.close()
        return f"Stored value {val} for sensor {sid} (Type {tid})\n", 201
    except Exception as e:
        return f"Error: {e}\n", 400

@app.route('/retrieve')
def retrieve_data():
    sid = request.args.get('SENSOR_ID')
    conn = sqlite3.connect('sensor_data.db')
    
    # La jointure se fait maintenant entre MEASUREMENTS et SENSORTYPE
    query = """
        SELECT st.SENSOR_TYPE, st.UNIT, m.TIMESTAMP, m.VALUE
        FROM MEASUREMENTS m
        JOIN SENSORTYPE st ON m.TYPE_ID = st.SENSOR_TYPE_ID
        WHERE m.SENSOR_ID = ?
        ORDER BY st.SENSOR_TYPE, m.TIMESTAMP
    """
    rows = conn.execute(query, (sid,)).fetchall()
    conn.close()

    if not rows: return "No data available.\n"

    output = f"Results for Sensor {sid}\n" + "-"*30 + "\n"
    current_type = None
    for s_type, unit, ts, val in rows:
        if s_type != current_type:
            output += f"\n[{s_type}]\n"
            current_type = s_type
        output += f"{ts} | {val} {unit}\n"

    return Response(output, mimetype='text/plain')

@app.route('/fetch')
def fetch():
    # 1. On récupère le type demandé dans l'URL (ex: Temperature)
    target_type = request.args.get('type')
    
    if not target_type:
        return "Erreur : le paramètre 'type' est obligatoire (ex: fetch?type=Temperature)", 400

    conn = sqlite3.connect('sensor_data.db')
    
    # 2. Requête SQL pour récupérer Position + Timestamp + Valeur pour un type T
    # On joint SENSORTYPE pour filtrer par nom (T) et SENSOR pour avoir la position (Lat/Long)
    query = """
        SELECT s.LATITUDE, s.LONGITUDE, m.TIMESTAMP, m.VALUE
        FROM MEASUREMENTS m
        JOIN SENSOR s ON m.SENSOR_ID = s.SENSOR_ID
        JOIN SENSORTYPE st ON m.TYPE_ID = st.SENSOR_TYPE_ID
        WHERE st.SENSOR_TYPE = ?
        ORDER BY m.TIMESTAMP ASC
    """
    
    cursor = conn.execute(query, (target_type,))
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return f"Aucune donnée trouvée pour le type : {target_type}", 404

    # 3. Construction du format Plain Text (CSV-like) pour Hadoop
    # Format : LATITUDE,LONGITUDE,TIMESTAMP,VALUE
    output = ""
    for lat, lon, ts, val in rows:
        output += f"{lat},{lon},{ts},{val}\n"
    
    # On renvoie le résultat en texte brut
    return Response(output, mimetype='text/plain')

# Route pour AJOUTER un type de capteur (Grade 4)
@app.route('/add_type', methods=['POST'])
def add_type():
    type_name = request.args.get('name')
    unit = request.args.get('unit')
    conn = get_db_connection()
    conn.execute('INSERT INTO SENSORTYPE (NAME, UNIT) VALUES (?, ?)', (type_name, unit))
    conn.commit()
    conn.close()
    return f"Type {type_name} added successfully!", 201

# Route pour SUPPRIMER un type de capteur (Grade 4)
@app.route('/delete_type', methods=['DELETE'])
def delete_type():
    type_id = request.args.get('id')
    conn = get_db_connection()
    # Le ON DELETE CASCADE dans ta DB supprimera les mesures automatiquement
    conn.execute('DELETE FROM SENSORTYPE WHERE ID = ?', (type_id,))
    conn.commit()
    conn.close()
    return f"Type ID {type_id} and all related measurements deleted!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
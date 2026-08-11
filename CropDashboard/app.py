from flask import Flask, render_template, request, redirect, url_for
import psycopg2

app = Flask(__name__)

# Database connection
conn = psycopg2.connect(
    dbname="Crop_recommendation",
    user="postgres",
    password="password",
    host="localhost",
    port="5432"
)

# Home Route
@app.route('/')
def home():
    return render_template('index.html')

# Route to Add Crop Data
@app.route('/add_crop', methods=['GET', 'POST'])
def add_crop():
    if request.method == 'POST':
        crop_name = request.form['crop_name']
        min_n = request.form['min_n']
        max_n = request.form['max_n']
        min_p = request.form['min_p']
        max_p = request.form['max_p']
        min_k = request.form['min_k']
        max_k = request.form['max_k']
        min_temp = request.form['min_temp']
        max_temp = request.form['max_temp']
        min_ph = request.form['min_ph']
        max_ph = request.form['max_ph']
        min_water = request.form['min_water']
        max_water = request.form['max_water']
        
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO crop_requirements (crop_name, min_n, max_n, min_p, max_p, min_k, max_k, min_temp, max_temp, min_ph, max_ph, min_water_req, max_water_req)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (crop_name, min_n, max_n, min_p, max_p, min_k, max_k, min_temp, max_temp, min_ph, max_ph, min_water, max_water))
        
        conn.commit()
        cur.close()
        return redirect(url_for('view_data'))
    
    return render_template('add_crop.html')


# Route to Edit Crop Data
@app.route('/update_crop/<int:crop_id>', methods=['GET', 'POST'])
def update_crop(crop_id):
    cur = conn.cursor()
    if request.method == 'POST':
        crop_name = request.form['crop_name']
        min_n = request.form['min_n']
        max_n = request.form['max_n']
        min_p = request.form['min_p']
        max_p = request.form['max_p']
        min_k = request.form['min_k']
        max_k = request.form['max_k']
        min_temp = request.form['min_temp']
        max_temp = request.form['max_temp']
        min_ph = request.form['min_ph']
        max_ph = request.form['max_ph']
        min_water = request.form['min_water']
        max_water = request.form['max_water']   

        cur.execute("""
            UPDATE crop_requirements 
                    SET crop_name=%s, min_n=%s, max_n=%s, min_p=%s, max_p=%s, 
                min_k=%s, max_k=%s, min_temp=%s, max_temp=%s, min_ph=%s, max_ph=%s, 
                min_water_req=%s, max_water_req=%s  WHERE crop_id=%s
        """, (crop_name, min_n, max_n, min_p, max_p, min_k, max_k, min_temp, max_temp, min_ph, max_ph, min_water, max_water, crop_id))
        conn.commit()
        cur.close()
        return redirect(url_for('view_data'))
    
    cur.execute("SELECT * FROM crop_requirements WHERE crop_id = %s", (crop_id,))
    crop = cur.fetchone()
    cur.close()
    return render_template('edit_crop.html', crop=crop)

# Route to Delete Crop Data
@app.route('/delete_crop/<int:crop_id>')
def delete_crop(crop_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM crop_requirements WHERE crop_id = %s", (crop_id,))
    conn.commit()
    cur.close()
    return redirect(url_for('view_data'))

# Route to Add Farm Data
@app.route('/add_farm', methods=['GET', 'POST'])
def add_farm():
    if request.method == 'POST':
        location = request.form['location']
        nitrogen = request.form['nitrogen']
        phosphorus = request.form['phosphorus']
        potassium = request.form['potassium']
        temperature = request.form['temperature']
        ph = request.form['ph']
        water_avail = request.form['water_avail']
        
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO farm_data (location, nitrogen, phosphorus, potassium, temperature, ph, water_avail)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (location, nitrogen, phosphorus, potassium, temperature, ph, water_avail))
        
        conn.commit()
        cur.close()
        return redirect(url_for('view_data'))
    
    return render_template('add_farm.html')

# Route to Edit Farm Data
@app.route('/update_farm/<int:farm_id>', methods=['GET', 'POST'])
def update_farm(farm_id):
    cur = conn.cursor()
    if request.method == 'POST':
        location = request.form['location']
        nitrogen = request.form['nitrogen']
        phosphorus = request.form['phosphorus']
        potassium = request.form['potassium']
        temperature = request.form['temperature']
        ph = request.form['ph']
        water_avail = request.form['water_avail']

        cur.execute("""
            UPDATE farm_data SET location=%s, nitrogen=%s, phosphorus=%s, potassium=%s, temperature=%s, ph=%s, water_avail=%s WHERE farm_id=%s
        """, (location, nitrogen, phosphorus, potassium, temperature, ph, water_avail, farm_id))
        conn.commit()
        cur.close()
        return redirect(url_for('view_data'))
    
    cur.execute("SELECT * FROM farm_data WHERE farm_id = %s", (farm_id,))
    farm = cur.fetchone()
    cur.close()
    return render_template('edit_farm.html', farm=farm)

# Route to Delete Farm Data
@app.route('/delete_farm/<int:farm_id>')
def delete_farm(farm_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM farm_data WHERE farm_id = %s", (farm_id,))
    conn.commit()
    cur.close()
    return redirect(url_for('view_data'))


# Route to View All Data
@app.route('/view_data')
def view_data():
    cur = conn.cursor()
    
    # Fetch crop data
    cur.execute("SELECT * FROM crop_requirements;")
    crops = cur.fetchall()
    
    # Fetch farm data
    cur.execute("SELECT * FROM farm_data;")
    farms = cur.fetchall()
    
    cur.close()
    
    return render_template('view_data.html', crops=crops, farms=farms)

# Run the Flask App
if __name__ == '__main__':
    app.run(debug=True)

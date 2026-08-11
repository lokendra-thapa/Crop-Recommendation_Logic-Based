from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

# Database connection details
DB_NAME = "Crop_recommendation"
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_HOST = "localhost"
DB_PORT = "5432"

def get_recommended_crops(nitrogen, phosphorus, potassium, temperature, ph, water_avail):
    """Fetch recommended crops based on user input."""
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        cur = conn.cursor()

        query = """
        SELECT crop_name FROM crop_requirements
        WHERE 
            %s BETWEEN min_n AND max_n
            AND %s BETWEEN min_p AND max_p
            AND %s BETWEEN min_k AND max_k
            AND %s BETWEEN min_temp AND max_temp
            AND %s BETWEEN min_ph AND max_ph
            AND %s BETWEEN min_water_req AND max_water_req;
        """
        cur.execute(query, (nitrogen, phosphorus, potassium, temperature, ph, water_avail))
        results = cur.fetchall()

        cur.close()
        conn.close()
        
        return [row[0] for row in results]

    except Exception as e:
        print("❌ Error:", e)
        return []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nitrogen = float(request.form["nitrogen"])
        phosphorus = float(request.form["phosphorus"])
        potassium = float(request.form["potassium"])
        temperature = float(request.form["temperature"])
        ph = float(request.form["ph"])
        water_avail = float(request.form["water_avail"])

        recommended_crops = get_recommended_crops(nitrogen, phosphorus, potassium, temperature, ph, water_avail)

        return render_template("result.html", crops=recommended_crops)
    
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

# import psycopg2

# # Database connection details
# DB_NAME = "Crop_recommendation"
# DB_USER = "postgres"
# DB_PASSWORD = "password"
# DB_HOST = "localhost"
# DB_PORT = "5432"

# def get_recommended_crops():
#     try:
#         # Connect to PostgreSQL
#         conn = psycopg2.connect(
#             dbname=DB_NAME,
#             user=DB_USER,
#             password=DB_PASSWORD,
#             host=DB_HOST,
#             port=DB_PORT
#         )
#         cur = conn.cursor()

#         # SQL Query to find suitable crops for each farm
#         query = """
#         SELECT 
#             f.location, 
#             c.crop_name 
#         FROM 
#             farm_data f
#         JOIN 
#             crop_requirements c
#         ON 
#             f.nitrogen BETWEEN c.min_n AND c.max_n
#             AND f.phosphorus BETWEEN c.min_p AND c.max_p
#             AND f.potassium BETWEEN c.min_k AND c.max_k
#             AND f.temperature BETWEEN c.min_temp AND c.max_temp
#             AND f.ph BETWEEN c.min_ph AND c.max_ph
#             AND f.water_avail BETWEEN c.min_water_req AND c.max_water_req;
#         """

#         cur.execute(query)
#         results = cur.fetchall()

#         # Print results
#         if results:
#             print("\n✅ Recommended Crops:")
#             for row in results:
#                 print(f"🌱 Farm: {row[0]} → Crop: {row[1]}")
#         else:
#             print("⚠️ No matching crops found!")

#         # Close connection
#         cur.close()
#         conn.close()

#     except Exception as e:
#         print("❌ Error:", e)

# # Run the function
# get_recommended_crops()


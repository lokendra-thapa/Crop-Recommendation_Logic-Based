# Crop Recommendation System

A Flask-based web application that combines two functional dashboards:
- a data management dashboard for storing crop and farm information
- a recommendation dashboard that suggests suitable crops based on farm conditions
  

## Overview

This project was developed to explore the integration of web technologies, backend logic, and database management in 
development of an intelligent agricultural decision-support system. It demonstrates how a Flask-based application can 
collect user input through an interactive frontend, process that data through server-side logic, and retrieve or store 
information in a PostgreSQL database. The system further illustrates how structured agricultural data can be used to 
generate meaningful recommendations, such as identifying suitable crops based on soil and environmental conditions.

The system consists of two separate Flask applications:

1. Crop Dashboard
   - Add, edit, delete, and view crop requirements
   - Add, edit, delete, and view farm data
   - Browse all stored records from one interface

2. Crop Recommendation System
   - Accepts farm input such as nitrogen, phosphorus, potassium, temperature, pH, and water availability
   - Recommends crops that match the given conditions

## Features

- Manage crop requirement data
- Manage farm data
- View and search records easily
- Recommend crops based on environmental and soil parameters
- Simple and clean web interface using Flask and Bootstrap
- PostgreSQL database support for persistent storage

## Tech Stack

- Python
- Flask
- PostgreSQL
- psycopg2
- HTML/CSS
- Bootstrap

## Project Structure

Crop_Recommedtaion_Logic_Based/
│
├── CropDashboard/
│   ├── app.py
│   ├── static/
│   └── templates/
│
├── CropRecommendationSystem/
│   ├── app.py
│   ├── static/
│   └── templates/
│
├── crop.py
└── README.md

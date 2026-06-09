# 🛒 E-Commerce Backend (FastAPI)

This is a simple backend API for an e-commerce system built using FastAPI. It allows users to manage products using REST APIs and test them using Swagger UI.

## 🚀 Features
- Check server status
- Add products (POST)
- View all products (GET)
- Get product by ID
- Swagger UI for API testing

## 🛠️ Technologies Used
- Python
- FastAPI
- Uvicorn

## ▶️ Run Project

pip install fastapi uvicorn  
py -m uvicorn main:app --reload  

Open:
http://127.0.0.1:8000  
http://127.0.0.1:8000/docs  

## 📌 API Endpoints
GET / → Home  
GET /products → Get all products  
POST /products → Add product  
GET /products/{id} → Get product by ID  

Example POST:
{
  "id": 1,
  "name": "Laptop",
  "price": 50000
}

Intern Id: CITS3784
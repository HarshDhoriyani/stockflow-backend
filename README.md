# StockFlow Backend – Inventory Management System

A backend implementation of **StockFlow**, a B2B inventory management platform designed to help businesses manage products across multiple warehouses and track inventory efficiently.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [API Endpoints](#api-endpoints)
- [Assumptions](#assumptions)
- [Notes](#notes)
- [Testing](#testing)
- [Demo](#demo)
- [Author](#author)
- [Submission](#submission)

---

## Features

- Product Creation API (with validation and error handling)
- Multi-warehouse Inventory Management
- Low Stock Alerts System
- Supplier Integration for Reordering
- Sales-based Stock Consumption Analysis
- Seed Script for Quick Database Setup

---

## Tech Stack

| Layer      | Technology          |
|------------|---------------------|
| Language   | Python              |
| Framework  | Flask               |
| ORM        | Flask-SQLAlchemy    |
| Database   | SQLite (development)|

---

## Project Structure

```
stockflow-backend/
│
├── app.py
├── config.py
├── extensions.py
├── seed.py
├── requirements.txt
│
├── models/
├── routes/
│
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/stockflow-backend.git
cd stockflow-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database (Seed Data)

```bash
python seed.py
```

This will:
- Create all required database tables
- Insert a sample company, warehouse, and product
- Add inventory records, supplier details, and sales data

### 5. Run the Application

```bash
python app.py
```

The development server will start at:

```
http://127.0.0.1:5000/
```

---

## API Endpoints

### Create Product

**POST** `/api/products`

**Request Body:**

```json
{
  "name": "Laptop",
  "sku": "LAP-001",
  "price": 50000,
  "warehouse_id": 1,
  "initial_quantity": 5
}
```

---

### Low Stock Alerts

**GET** `/api/companies/{company_id}/alerts/low-stock`

**Example Request:**

```
http://127.0.0.1:5000/api/companies/1/alerts/low-stock
```

**Sample Response:**

```json
{
  "alerts": [
    {
      "product_id": 1,
      "product_name": "Laptop",
      "sku": "LAP-001",
      "warehouse_id": 1,
      "warehouse_name": "Main Warehouse",
      "current_stock": 5,
      "threshold": 10,
      "days_until_stockout": 5,
      "supplier": {
        "id": 1,
        "name": "Tech Supplier",
        "contact_email": "orders@techsupplier.com"
      }
    }
  ],
  "total_alerts": 1
}
```

---

## Assumptions

- Recent sales are defined as activity within the last **30 days**
- Each product has a configurable **low stock threshold**
- Inventory is tracked independently **per warehouse**
- A single supplier is returned per product (simplified model)
- Stockout prediction is calculated based on **average daily sales**

---

## Notes

- SQLite is used for development purposes only
- The `.db` file is excluded from version control via `.gitignore`
- Running the seed script resets the database to ensure consistent test data

---

## Testing

- All API endpoints were tested using **Postman**
- Screenshots of test results are included in the assignment document

---

## Demo

The low stock alerts API successfully returns:

- Product details and SKU
- Warehouse information
- Current stock levels and threshold
- Supplier contact information
- Estimated days until stockout

---

## Author

**Harsh Dhoriyani**

---

## Submission

This repository contains the complete backend implementation submitted for the **Backend Developer Assignment – StockFlow**.
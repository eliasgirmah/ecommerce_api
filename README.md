# 🛍️ Internal Staff E-Commerce Product API  
**Flexible Purchase Options with Savings and Credit Integration**

### 👨‍💻 Author: Elias Girma  
**Date:** October 2025  
**Version:** 1.0  
**Framework:** Django REST Framework (DRF) + JWT Authentication

---

## 📖 Overview

The **Internal Staff E-Commerce Product API** is a backend system that enables employees to purchase internal company products using **three flexible payment methods**:

1. 💵 **Direct Purchase** – Pay 100% upfront.  
2. 💰 **Savings + Credit Purchase** – Save at least 25% of the product’s price and use internal credit for the remaining balance.  
3. 🧾 **Full Credit Purchase** – For credit-approved products only.

The platform includes **user roles, product management, voluntary savings tracking, credit usage, payments, and financial reports** — all integrated into a secure RESTful API.

---

## ⚙️ Key Features

- 👥 **User Management**
  - Admin and Employee roles
  - JWT Authentication (login, register, profile)
- 🛒 **Product & Category Management**
  - CRUD for products and categories
  - Purchase option handling
- 💰 **Savings & Credit Management**
  - Employees can save toward a product
  - 25% savings threshold validation
  - Track deposits and withdrawals
- 💳 **Order & Payment Processing**
  - Handles different payment methods
  - Tracks completed and pending payments
- 📊 **Reports & Logs**
  - Financial summaries for admins
  - Audit log for system events
  - Feedback and notifications system

---

## 🧩 Tech Stack

| Component | Technology |
|------------|-------------|
| **Backend Framework** | Django 5.x |
| **API Framework** | Django REST Framework |
| **Authentication** | JWT (SimpleJWT) |
| **Database** | SQLite (default) / PostgreSQL (production) |
| **Tools** | Postman, Git, VS Code |
| **Language** | Python 3.11+ |

---

## 🗄️ Database Schema (Models Summary)

- **User** – Custom user with roles, department, and credit limit  
- **Category** – Product grouping (e.g., Electronics, Furniture)  
- **Product** – Items for purchase with price, stock, and purchase options  
- **Order** – Purchase record per employee  
- **Payment** – Linked to each order (Direct, Credit, Savings)  
- **ProductSavings** – Tracks savings plans toward a product  
- **SavingsTransaction** – Records deposits/withdrawals  
- **CreditTransaction** – Logs credit use and repayments  
- **AuditLog**, **Notification**, **SystemSetting**, **Feedback**

---

## 🔐 Authentication Flow

The system uses **JWT authentication** via `djangorestframework-simplejwt`.

### 1️⃣ Obtain Token
**POST** `/api/token/`
```json
{
  "username": "admin",
  "password": "yourpassword"
}

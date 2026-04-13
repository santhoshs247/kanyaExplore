# 🌿 KanyaExplore — One-Stop Tourist Portal for Kanyakumari

> A dedicated, verified digital platform to discover, plan, and book experiences in Kanyakumari — empowering tourists and uplifting tribal communities.

---

## 📌 Project Idea & Problem Statement

Kanyakumari, known for its stunning green cover, serene lakes, and rich tribal culture, lacks a **dedicated verified portal** where tourists can access reliable information and book accommodation. This gap limits tourist footfall, reduces local economic growth, and leaves tribal livelihoods underserved.

**KanyaExplore** solves this by acting as a **single, trusted platform** for everything a tourist needs in the region. It is a full-stack web application that connects tourists with local businesses, tribal communities, and verified travel information—all in one place with a beautiful, eco-friendly UI.

---

## 🚀 How It Works & Core Features

KanyaExplore is structured around three main user roles: **Tourists, Vendors/Tribal Sellers, and Administrators.**

| Module | Description | Status |
|---|---|---|
| 🗺️ **Explore** | Discover destinations, trails, lakes & eco-zones with photos and ratings. | ✅ Active |
| 🏡 **Stay** | Browse and book verified hotels, tribal homestays & eco-lodges. | ✅ Active |
| 🎟️ **Experiences** | Book guided treks, cultural tours & local events. | ✅ Active |
| 🛍️ **Marketplace** | Purchase authentic tribal handicrafts and local products directly. | ✅ Active |
| 🔐 **Authentication** | Secure Registration/Login flow for different user roles. | ✅ Active |
| 🧭 **Trip Planner** | AI-assisted itinerary builder tailored to preferences. | ⏳ Planned |
| 📊 **Dashboards** | Dedicated dashboards for tourists to manage bookings. | ⏳ Planned |

---

## 🛠️ Tech Stack & Architecture

- **Backend Architecture**: Python 3.11+ using the **Flask** web framework.
- **Database**: MySQL managed via **Flask-SQLAlchemy** ORM.
- **Authentication**: **Flask-Login** for session management and **PyMySQL** with `cryptography` for secure `caching_sha2_password` hashing.
- **Frontend**: Vanilla HTML5, CSS3, and JavaScript, heavily utilizing a responsive dark mode aesthetic with forest-green accents.
- **Design Pattern**: Application Factory Pattern with Flask Blueprints (`main` and `auth`).

---

## ⚙️ Local Setup and Installation Guide

Follow these steps to run the KanyaExplore application locally on your machine.

### 1. Prerequisites
- **Python 3.10+** installed
- **MySQL Server** installed and running
- **Git** (optional, for version control)

### 2. Database Setup
Ensure you have a local MySQL server running. Create the database using the MySQL CLI or a tool like MySQL Workbench:
```sql
CREATE DATABASE kanyaexplore_db;
```
*(By default, the app looks for a user `root` with password `sandy566` at `localhost`. You can change this via the `DATABASE_URL` environment variable in `config.py`)*.

### 3. Clone & Environment Setup
Clone the repository and set up a virtual environment:

```bash
# Navigate to the project directory
cd project

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
.\venv\Scripts\activate
# On MacOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
Install all required Python packages securely. 

```bash
# Install core requirements
pip install -r requirements.txt

# IMPORTANT: Install cryptography to support MySQL 8+ modern auth hashing
pip install cryptography
```

### 5. Initialize and Run the Application
Start the Flask development server. This will automatically create all missing database tables under the app context.

```bash
# Run the application
python backend/app.py
```

You should see the output:
```text
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```
Open **http://127.0.0.1:5000** in your browser to start exploring!

---

## 📁 Project Structure

```text
e:\project\
├── backend\               # Python backend
│   ├── routes\            # Flask Blueprints (Controllers)
│   │   ├── auth.py        # Registration, Login, Logout
│   │   ├── dashboard.py   # User profiles & private routes
│   │   └── main.py        # Public-facing views (Home, Explore)
│   ├── app.py             # Main Application Factory
│   ├── config.py          # App Configuration & DB URIs
│   ├── extensions.py      # SQLAlchemy DB & LoginManager Init
│   └── models.py          # MySQL Database Schema Definitions
├── static\                # Static Frontend Assets
│   ├── css\               # Stylesheets (style.css)
│   ├── img\               # Image assets
│   └── js\                # Client-Side Scripts
├── templates\             # HTML Interface Pages (Jinja2)
│   ├── auth\              # Login & Register views
│   ├── dashboard\         # Protected profile views
│   ├── base.html          # Global Layout Template
│   └── index.html         # Homepage
├── PAGES.md               # Detailed Website Page Routing
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

---

*Built with ❤️ to celebrate and preserve the beautiful heritage of Kanyakumari.*

# FLEET
### Generative AI–Powered Fleet Operations Intelligence System

**Fleet** is an enterprise-grade AI-powered web platform for managing heavy-duty vehicle operations. It merges deterministic fleet management (vehicles, trips, fuel, maintenance) with predictive machine learning and generative AI workflows.

---

## 🚀 Features

### Core Operations
- **Role-Based Access Control**: Secure separation between Admins, Fleet Managers, and Drivers.
- **Vehicle & Driver Management**: Track assignments, locations, and health statuses.
- **Trip & Route Intelligence**: Log trips, monitor costs, and analyze route efficiency.
- **Maintenance & Fuel**: Predictive maintenance scheduling and fuel burn optimization.

### Generative AI & Machine Learning
- **Fleet AI Assistant**: Conversational Hugging Face LLM interface to query operational data.
- **RAG Document Engine**: FAISS-powered semantic search across technical manuals and fleet policies.
- **Predictive Maintenance**: Early warning systems driven by Scikit-Learn.

### Enterprise Infrastructure
- **Workflow Automation**: Human-in-the-loop approvals for AI-generated recommendations.
- **Background Processing**: Celery & Redis for asynchronous report generation and model inference.
- **REST APIs**: Endpoints for external GPS telemetry ingestion.

---

## 🛠️ Technology Stack

- **Backend**: Python 3.11, Django 5.x, Django REST Framework
- **Database**: MySQL 8.0 (Django ORM)
- **Background Jobs**: Celery, Redis
- **AI/ML**: Hugging Face Transformers, Sentence Transformers, FAISS, PyTorch, Scikit-learn
- **Frontend**: Custom Bootstrap 5, Glassmorphism UI, JS ES6+, Chart.js, Leaflet.js (OpenStreetMap)

---

## 📦 Installation & Setup

### 1. Prerequisites
- Python 3.11+
- MySQL 8.0
- Redis Server (local or remote)

### 2. Environment Configuration
Clone the repository and set up your virtual environment:
```bash
git clone https://github.com/your-org/fleet.git
cd fleet
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install dependencies (ensure PyTorch and Transformers are installed based on your OS requirements):
```bash
pip install -r requirements.txt
```

Create your `.env` file:
```bash
cp .env.example .env
```
*Edit `.env` and add your Database credentials, `SECRET_KEY`, and `HUGGINGFACE_TOKEN`.*

### 3. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Demo Data Initialization (Optional)
Seed the database with safe, fictional presentation data:
```bash
python manage.py seed_demo_data
```
*(This also creates an admin user: `admin@fleet.example.com` / `demo_password_123`)*

---

## ⚙️ Running the Application

For full functionality, you need to run three separate processes:

**1. The Django Web Server**
```bash
python manage.py runserver
```

**2. The Celery Worker (Background Tasks)**
```bash
# On Linux/Mac:
celery -A fleet_ai worker -l info
# On Windows (use solo pool):
celery -A fleet_ai worker -l info --pool=solo
```

**3. The Redis Broker**
Ensure Redis is running on `localhost:6379` (or the URL defined in your `.env`).

---

## 🔒 Security & Deployment

- **Environment Variables**: Never commit `.env` or hardcode API keys.
- **Production Server**: Use Nginx as a reverse proxy serving static files, with Gunicorn managing the Django WSGI application.
- **HTTPS**: TLS/SSL is required in production.
- **Database**: Do NOT use SQLite in production. Configure MySQL with a dedicated user and strong password.

---

## 📚 Documentation

Detailed documentation for developers and operators is located in the `/docs` directory (coming soon), including:
- **AI Architecture Guide**: Detailed explanation of the deterministic-to-generative pipeline.
- **API Reference**: Endpoints and Authentication.
- **Disaster Recovery**: Backup strategies for the MySQL database and FAISS index.

---

*Fleet Operations Intelligence System © 2026*

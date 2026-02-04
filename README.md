# Healthcare Management System

A comprehensive healthcare management system built with Flask, featuring patient management, doctor assignment, MRI analysis with AI, and OCR capabilities.

## 🏥 Features

- **Patient Management**: Register, update, and manage patient records
- **Doctor Management**: Doctor profiles, specialization tracking, and patient assignment
- **Admin Dashboard**: System administration and user management
- **MRI Analysis**: AI-powered tumor detection and segmentation
- **OCR Integration**: Medical report text extraction
- **Chatbot**: AI assistant for medical queries
- **Report Generation**: Automated medical reports and prescriptions

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **AI/ML**: PyTorch, TensorFlow, OpenCV
- **OCR**: Tesseract
- **Frontend**: HTML, CSS, JavaScript

## 📋 Prerequisites

- Python 3.8+
- MySQL 8.0+
- MySQL Workbench
- Tesseract OCR (included in project)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd "paitent dashboard"
```

### 2. Set up Python Virtual Environment

```bash
# Create virtual environment
python -m venv ocrenv

# Activate virtual environment
# Windows:
ocrenv\Scripts\activate
# Linux/Mac:
# source ocrenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

#### Import Database Schema

1. Open **MySQL Workbench**
2. Create a new database named `healthcare`:
   ```sql
   CREATE DATABASE healthcare;
   ```
3. Import the database schema:
   - Go to **Server** → **Data Import**
   - Select **Import from Self-Contained File**
   - Browse to `healthcare.sql` in your project directory
   - Select `healthcare` as the target schema
   - Click **Start Import**

#### Configure Database Connection

**⚠️ SECURITY WARNING**: Never commit passwords to version control!

1. Rename `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` file with your MySQL credentials:
   ```env
   DB_HOST=localhost
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_NAME=healthcare
   SECRET_KEY=your_secret_key_here_change_this_in_production
   ```

### 5. Install Tesseract OCR (if not already installed)

The project includes Tesseract-OCR in the `Tesseract-OCR` folder. Add it to your system PATH:

```bash
# Add to system PATH (Windows)
set PATH=%PATH%;C:\path\to\your\project\Tesseract-OCR
```

## ▶️ Running the Application

### Method 1: Using setup_env.bat (Windows)

```bash
setup_env.bat
```

### Method 2: Manual Start

```bash
# Activate virtual environment
ocrenv\Scripts\activate

# Run the application
python app.py
```

The application will start on `http://localhost:5000`

## 🔐 Security Best Practices

### Before Pushing to GitHub:

1. **Update your MySQL password**:
   ```sql
   -- In MySQL Workbench, run:
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_new_secure_password';
   ```

2. **Update `.env` file** with new password

3. **Verify `.gitignore`** includes sensitive files:
   ```
   .env
   *.pyc
   __pycache__/
   ocrenv/
   .vscode/
   .idea/
   ```

4. **Never commit passwords**:
   - Remove passwords from `db_connect.py`
   - Use environment variables only
   - The `.env` file is already in `.gitignore`

### Sample `.gitignore` (already included):

```
# Environment variables
.env

# Python
*.pyc
__pycache__/
*.pyo
*.pyd
.Python
*.so
.coverage

# Virtual Environment
ocrenv/
venv/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Database
*.sql

# OS
.DS_Store
Thumbs.db
```

## 👥 Default Users (from healthcare.sql)

### Admin Users:
- **Email**: aliashraf@gmail.com, **Password**: 123
- **Email**: shayokhsarker@gmail.com, **Password**: syk123

### Doctor Users:
- **Email**: ali.ashraf@example.com, **Password**: 1234
- **Email**: zunayed@example.com, **Password**: 1234

### Patient Users:
- **Email**: sadia.islam@example.com, **Password**: 123
- **Email**: niha@example.com, **Password**: 123

## 📁 Project Structure

```
paitent dashboard/
├── controllers/           # Route controllers
├── models/               # Database models and AI models
├── templates/            # HTML templates
├── static/               # CSS, JS, images
├── Tesseract-OCR/        # OCR engine
├── app.py               # Main Flask application
├── db_connect.py        # Database connection
├── requirements.txt     # Python dependencies
├── healthcare.sql       # Database schema
├── .env                 # Environment variables (gitignored)
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🤖 AI Features

### MRI Analysis
- Tumor classification (Meningioma, Glioma, Pituitary)
- Tumor segmentation with mask generation
- Confidence scoring

### OCR Capabilities
- Medical report text extraction
- Image preprocessing for better accuracy

## 🛠️ Development

### Adding New Features

1. Create new routes in `controllers/`
2. Add models in `models/`
3. Create templates in `templates/`
4. Update `app.py` to register blueprints

### Database Modifications

1. Update `healthcare.sql` with new schema
2. Test locally before committing
3. Update README with changes

## 🐛 Troubleshooting

### Common Issues:

1. **MySQL Connection Error**:
   - Check if MySQL service is running
   - Verify credentials in `.env`
   - Ensure `healthcare` database exists

2. **Module Not Found**:
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt`

3. **Tesseract Not Found**:
   - Verify Tesseract path in `.env`
   - Add Tesseract to system PATH

4. **Port Already in Use**:
   - Change port in `app.py`: `app.run(debug=True, port=5001)`

## 📝 License

This project is for educational purposes.

## 👥 Team

- **Md Ali Ashraf** - Head Admin
- **Shayokh Sarker** - Developer
- **Zunayed Ahmed** - Developer

## 📞 Support

For issues and questions, please contact the development team.
import os
import sys
from dotenv import load_dotenv

def setup_environment():
    """Setup environment variables and check dependencies"""
    
    print("🏥 Healthcare Management System - Setup")
    print("=" * 50)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Creating .env file...")
        
        # Create .env file with default values
        with open('.env', 'w') as f:
            f.write("""# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=healthcare

# Flask Configuration
SECRET_KEY=your_secret_key_here_change_this_in_production
FLASK_ENV=development
FLASK_DEBUG=True

# Tesseract OCR Path (if needed)
TESSERACT_PATH=C:\\\\Program Files\\\\Tesseract-OCR\\\\tesseract.exe
""")
        print("✅ .env file created!")
        print("⚠️  Please update the .env file with your MySQL credentials!")
        return False
    
    # Load environment variables
    load_dotenv()
    
    # Check required environment variables
    required_vars = ['DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_NAME', 'SECRET_KEY']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("Please update your .env file with all required values!")
        return False
    
    print("✅ Environment variables loaded successfully!")
    
    # Check if virtual environment exists
    if not os.path.exists('ocrenv'):
        print("⚠️  Virtual environment not found!")
        print("Please run: python -m venv ocrenv")
        return False
    
    print("✅ Virtual environment found!")
    
    # Check if requirements are installed
    try:
        import flask
        import mysql.connector
        import dotenv
        print("✅ Required Python packages installed!")
    except ImportError as e:
        print(f"❌ Missing Python package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Make sure MySQL is running")
    print("2. Import healthcare.sql into MySQL Workbench")
    print("3. Update your MySQL password in .env file")
    print("4. Run: python app.py")
    
    return True

if __name__ == "__main__":
    setup_environment()
# Real Estate Management System - Django Migration

## Overview
This project is a complete 1:1 migration of a core-PHP Real Estate Management System to a modern **Django** architecture. The migration preserves 100% of the original frontend aesthetics and functionality while establishing a secure, scalable backend.

## Key Features Fully Migrated
1. **Core Models**: `Admin`, `UserProfile`, `Property`, `Enquiry`, `Feedback`, `Page`, `Country`, `State`, `City`, and `PropertyType` schemas effectively mapped for Django ORM.
2. **Public User Experience**: Smooth dual-auth, dynamic filtering on property pages (typewise, citywise, statuswise), live property listings with paginations, automated BMI-style ROI Calculator.
3. **Complex Admin Controls**: The backend admin dashboard `/admin-panel/login/` offers 12 management controls including "Between Dates Reports" and dynamic UI configurations (Page titles/Contact info).
4. **Media Processing**: 100% functional dynamic media upload handlers mapped for Property features (primary slice and up to 5 individual gallery photos) along with broker auto-avatar syncing. 

## Environment Setup
1. Duplicate `.env.example` to `.env` and fill in the values.
2. Initialize virtual environment: `python -m venv venv`
3. Activate environment: `.\venv\Scripts\activate` (Windows) / `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`

## Running Locally
```bash
python manage.py runserver
```

### Known Migration Adjustments
* **Passwords**: PHP `MD5` hashing was preserved to allow immediate continuity for old database queries, but should ideally be flagged for Python's PBKDF2 upgrades in Production.
* **404 / 500 Pages**: Rebound generic missing URL/server errors back to formatted `template` paths matching your `assets` designs. Set `DEBUG=False` in `.env` to visualize.

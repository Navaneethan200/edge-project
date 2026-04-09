# 🚀 Complete Setup Guide - AI Edge Agent Frontend + Backend

## Overview

This guide will help you set up both the React frontend and Flask backend to create a fully functional AI Edge Agent system with authentication.

---

## Prerequisites

- **Node.js** (v14+) and npm: [Download](https://nodejs.org/)
- **Python** (v3.7+): [Download](https://www.python.org/)
- **Git** (optional): [Download](https://git-scm.com/)

### Verify Installation

```bash
node --version
npm --version
python --version
pip --version
```

---

## Step 1: Backend Setup (Flask)

### 1.1 Create Backend Directory

```bash
mkdir backend
cd backend
```

### 1.2 Create Python Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 1.3 Install Backend Dependencies

```bash
pip install flask flask-cors
```

### 1.4 Create Flask Application

Create a file named `app.py` and use the template from `BACKEND_TEMPLATE.py`:

```bash
# Copy the backend template
copy BACKEND_TEMPLATE.py app.py    # Windows
# or
cp BACKEND_TEMPLATE.py app.py      # macOS/Linux
```

Or manually create `app.py` with the content from `BACKEND_TEMPLATE.py`

### 1.5 Run Backend Server

```bash
python app.py
```

Expected output:
```
 * Running on http://0.0.0.0:5000
 * Press CTRL+C to quit
```

✅ Backend is running!

---

## Step 2: Frontend Setup (React)

### 2.1 Navigate to Frontend Directory

Open a **new terminal** window (don't close the Flask terminal):

```bash
cd frontend
```

### 2.2 Install Frontend Dependencies

```bash
npm install
```

This will install:
- React 18
- React Router 6
- Axios
- React Scripts

### 2.3 Configure API URL

The frontend is pre-configured to connect to `http://localhost:5000`

If your backend runs on a different URL, edit `.env`:

```env
REACT_APP_API_URL=http://localhost:5000
```

### 2.4 Start Frontend Development Server

```bash
npm start
```

Expected output:
```
Compiled successfully!
You can now view your app in the browser.
Open http://localhost:3000 to view it in your browser.
```

✅ Frontend is running!

---

## Step 3: Test the Application

### 3.1 Open in Browser

Go to: `http://localhost:3000`

### 3.2 Sign Up

1. Click "Sign up here" link on login page
2. Enter username: `demo`
3. Enter password: `demo123`
4. Click "Sign Up"
5. Should see success message and redirect to login

### 3.3 Login

1. Enter username: `demo`
2. Enter password: `demo123`
3. Click "Login"
4. Should redirect to Dashboard

### 3.4 Dashboard Features

**Test Task Processing:**
- Adjust the slider to different task sizes
- Click "Run Task"
- Should see EDGE/CLOUD decision and execution time

**Test Device Status:**
- Click "Refresh Status"
- Should see CPU and Memory usage bars

**Test Model Update:**
- Click "Update Model"
- Should see success message

### 3.5 Logout

- Click "Logout" button in navbar
- Should redirect to login page

---

## Project Structure

```
ai-edge-agent/
├── backend/
│   ├── venv/                  (Python virtual environment)
│   ├── app.py                 (Flask application)
│   ├── users.db               (SQLite database - auto-created)
│   └── requirements.txt        (Python dependencies)
│
└── frontend/
    ├── node_modules/          (npm packages)
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── pages/
    │   │   ├── Login.js
    │   │   ├── Signup.js
    │   │   ├── Dashboard.js
    │   │   └── *.css
    │   ├── components/
    │   │   ├── Navbar.js
    │   │   └── Navbar.css
    │   ├── context/
    │   │   └── AuthContext.js
    │   ├── App.js
    │   ├── api.js
    │   └── index.js
    ├── package.json
    ├── .env
    └── README.md
```

---

## Common Issues & Solutions

### Issue: "Failed to fetch device status"

**Cause:** Backend not running or API URL incorrect

**Solution:**
1. Ensure Flask backend is running on port 5000
2. Check `.env` file has correct `REACT_APP_API_URL`
3. Check browser console for exact error

### Issue: "Cannot POST /signup"

**Cause:** Backend not running

**Solution:**
```bash
# Terminal 1
cd backend
python app.py
```

### Issue: CORS Error

**Cause:** Backend doesn't have CORS enabled

**Solution:** Add to Flask app.py:
```python
from flask_cors import CORS
CORS(app)  # Add this line after Flask() initialization
```

### Issue: Port 5000 already in use

**Solution:**
```bash
# Change port in app.py
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change to different port

# Also update .env in frontend
REACT_APP_API_URL=http://localhost:5001
```

### Issue: npm install fails

**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

---

## Advanced Configuration

### Enable HTTPS

For production, use HTTPS:

```bash
# Generate SSL certificate
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
```

### Use PostgreSQL Instead of SQLite

Update `app.py`:

```python
import psycopg2
# Replace sqlite3 with PostgreSQL connection
```

### Scaling Tips

1. **Add Caching:**
   ```python
   from flask_caching import Cache
   cache = Cache(app, config={'CACHE_TYPE': 'simple'})
   ```

2. **Add Logging:**
   ```python
   import logging
   logging.basicConfig(level=logging.INFO)
   ```

3. **Add Rate Limiting:**
   ```python
   from flask_limiter import Limiter
   limiter = Limiter(app)
   ```

---

## Deployment

### Frontend (Vercel, Netlify, GitHub Pages)

```bash
cd frontend
npm run build
# Deploy the 'build' folder to your hosting
```

### Backend (Heroku, Railway, Render)

```bash
cd backend
# Create Procfile with: web: python app.py
git push heroku main
```

---

## File Checklist

✅ **Backend:**
- [ ] `app.py` (Flask application)
- [ ] Virtual environment activated
- [ ] Flask and flask-cors installed

✅ **Frontend:**
- [ ] All files in `src/` directory created
- [ ] `package.json` installed
- [ ] `.env` configured with correct API URL

---

## Database

### SQLite (Default)

- File: `backend/users.db`
- Created automatically when backend runs
- To reset: Delete `users.db` file and restart

### View Database

**Using Python:**
```python
import sqlite3
conn = sqlite3.connect('users.db')
c = conn.cursor()
c.execute('SELECT * FROM users')
print(c.fetchall())
```

---

## Development Tips

### Frontend Development

```bash
# If you want to modify components:
npm start    # Auto-reloads on file changes

# To see API calls in action:
# Open Developer Tools (F12) → Network tab → Make requests
```

### Backend Development

```bash
# Enable debug mode for detailed error messages
# Already enabled in BACKEND_TEMPLATE.py with debug=True

# Add print statements for debugging
print(f"User login attempt: {username}")
```

---

## Next Steps

### Session 1: Get It Working (Done! 🎉)
- ✅ Set up Flask backend
- ✅ Set up React frontend
- ✅ Test authentication flow
- ✅ Test dashboard features

### Session 2: Customization
- Add real task processing logic
- Implement actual system monitoring
- Add database persistence
- Customize styling

### Session 3: Production Ready
- Add comprehensive error handling
- Add unit tests
- Deploy to production
- Monitor performance

---

## Useful Commands

| Command | Purpose |
|---------|---------|
| `npm start` | Start React dev server |
| `npm run build` | Build for production |
| `python app.py` | Start Flask server |
| `npm install` | Install dependencies |
| `pip install -r requirements.txt` | Install Python deps |
| `deactivate` | Exit Python venv |

---

## Resources

- [React Documentation](https://react.dev/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Router](https://reactrouter.com/)
- [Axios Documentation](https://axios-http.com/)
- [SQLite Tutorial](https://www.sqlite.org/docs.html)

---

## Support

If you run into issues:

1. **Check the browser console** (F12 → Console)
2. **Check the Flask terminal** for error messages
3. **Check network tab** (F12 → Network) for API response
4. **Check .env file** for correct API URL
5. **Make sure both servers are running** in separate terminals

---

## Quick Start (One Command - After Initial Setup)

**Terminal 1 (Backend):**
```bash
cd backend && python app.py
```

**Terminal 2 (Frontend):**
```bash
cd frontend && npm start
```

---

**You're all set! Happy hacking! 🚀**

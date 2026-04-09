# AI Edge Agent - React + Flask Setup
## Quick Reference Guide

### 📦 All Files Created

**Frontend Files:**
```
src/
├── pages/
│   ├── Login.js              ← Login page component
│   ├── Signup.js             ← Sign up page component
│   ├── Dashboard.js          ← Protected dashboard page
│   ├── Auth.css              ← Auth pages styling
│   └── Dashboard.css         ← Dashboard styling
├── components/
│   ├── Navbar.js             ← Navigation bar with logout
│   └── Navbar.css            ← Navbar styling
├── context/
│   └── AuthContext.js        ← Authentication state management
├── App.js                    ← Main app with routing & protected routes
├── App.css                   ← App styling
├── api.js                    ← API client configuration
└── index.js                  ← React entry point

public/
└── index.html                ← HTML template

Root Files:
├── package.json              ← npm dependencies
├── .env                      ← Environment variables
├── .gitignore                ← Git ignore file
└── README.md                 ← Complete documentation
```

### 🔧 Backend Files

```
Backend:
├── app.py (or your existing Flask app)  ← Must implement these endpoints
└── requirements.txt                     ← Python dependencies

Required Endpoints:
POST   /signup                ← Create new user
POST   /login                 ← Authenticate user
GET    /status                ← Get device status
POST   /process               ← Process task (EDGE/CLOUD decision)
POST   /update                ← Update model
```

---

## 🚀 Quick Start (3 Easy Steps)

### Step 1: Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
# OR manually:
pip install flask==2.3.2 flask-cors==4.0.0
```

### Step 2: Start Backend Server
```bash
# From backend folder
python app.py

# Expected: Running on http://0.0.0.0:5000
```

### Step 3: Setup & Start Frontend (New Terminal)
```bash
cd frontend
npm install              # First time only
npm start               # Starts on http://localhost:3000
```

**You're Done! 🎉**

---

## 🔑 Key Features Implemented

✅ **Authentication**
- Sign up with username/password
- Login with credentials validation
- Session stored in localStorage
- Logout clears session

✅ **Protected Routes**
- Dashboard only accessible after login
- Automatic redirect to login if not authenticated
- Loading state while checking auth

✅ **Dashboard**
- Task processing with adjustable size slider
- EDGE/CLOUD decision display
- Device status monitoring (CPU, Memory)
- Model update functionality
- Refresh capabilities

✅ **UI/UX**
- Modern gradient design (purple theme)
- Responsive layout (mobile, tablet, desktop)
- Smooth animations and transitions
- Clean, hackathon-ready interface
- Error messages and loading states

---

## 📝 Example Test Credentials

After backend is running, create an account or use:
- Username: `demo`
- Password: `demo123`

---

## 🔌 Backend Integration Points

Your Flask backend needs to return JSON in these formats:

**1. Signup Response:**
```json
{
  "message": "User created successfully"  // or error message
}
```

**2. Login Response:**
```json
{
  "message": "Login successful",
  "username": "demo"  // Optional but used if present
}
```

**3. Process Response:**
```json
{
  "decision": "EDGE",           // or "CLOUD"
  "result": "Task completed",
  "execution_time": 150,
  "task_size": 50
}
```

**4. Status Response:**
```json
{
  "cpu_usage": 45,
  "memory_usage": 62,
  "status": "healthy"           // or "warning"
}
```

**5. Update Response:**
```json
{
  "message": "Model updated successfully"
}
```

---

## 🛠️ Environment Variables

**Frontend (.env):**
```env
REACT_APP_API_URL=http://localhost:5000
```

**Backend (app.py):**
- Port: 5000 (configurable in `if __name__ == '__main__'`)
- Debug: True (for development)
- CORS: Enabled (for frontend communication)

---

## 📱 Component Hierarchy

```
App (Main)
├── Navbar
│   ├── User Display
│   └── Logout Button
└── Router
    ├── /login → Login (Public)
    ├── /signup → Signup (Public)
    ├── /dashboard → Dashboard (Protected)
    └── /* → Redirect to /dashboard
```

---

## 🎨 Color Scheme

- **Primary:** #667eea (Purple)
- **Secondary:** #764ba2 (Dark Purple)
- **Background:** Gradient blend
- **Text:** #333 (Dark Gray)
- **Success:** #3c3 (Green)
- **Error:** #c33 (Red)
- **Warning:** #ff9800 (Orange)

---

## 💾 Data Storage

**Frontend:**
- User info stored in `localStorage` under key `user`
- Persists across page refreshes
- Cleared on logout

**Backend:**
- SQLite database (`users.db`)
- Passwords hashed with SHA-256
- Table: `users` (id, username, password, created_at)

---

## 🧪 Testing Checklist

Before demo, test:

- [ ] Backend starts without errors
- [ ] Frontend connects to backend
- [ ] Sign up creates new user
- [ ] Login works with correct credentials
- [ ] Login fails with wrong credentials
- [ ] Logged-in user sees dashboard
- [ ] Not logged-in user redirected to login
- [ ] Task processing returns EDGE/CLOUD
- [ ] Device status shows CPU/Memory
- [ ] Update model returns success
- [ ] Logout clears session and redirects

---

## 🐛 Debugging Tips

**Frontend Issues:**
```
1. Open F12 → Console for errors
2. Check Network tab for API responses
3. Check localStorage (F12 → Application → Storage)
4. Check .env for correct REACT_APP_API_URL
```

**Backend Issues:**
```
1. Check terminal for error messages
2. Test endpoints with curl or Postman
3. Check database (users.db) exists
4. Verify CORS is enabled
5. Check port 5000 is not in use
```

---

## 📚 Additional Documentation

- **README.md** - Full feature documentation
- **SETUP_GUIDE.md** - Detailed setup instructions
- **BACKEND_TEMPLATE.py** - Example Flask implementation
- **Code Comments** - Inline documentation in files

---

## 🚢 Deployment Ready

Frontend files are optimized for production:

```bash
npm run build           # Creates optimized build/
```

Deploy `build/` folder to:
- Vercel
- Netlify
- GitHub Pages
- Any static hosting

---

## ✨ Top Tips for Hackathon

1. **Test Early** - Run both servers before adding features
2. **Use MiniMally** - No heavy libraries, focus on core functionality
3. **Error Messages** - Show helpful error messages to users
4. **Loading States** - Disable buttons while loading
5. **Clean UI** - Modern design impresses judges
6. **Demo Flow** - Sign up → Login → Dashboard → Features

---

## 🎯 Next Steps

1. **Immediate:** Run setup (backend + frontend)
2. **Test:** Verify all features work
3. **Customize:** Update your actual task processing logic
4. **Demo:** Show to judges!

---

**You have everything you need! 🎉 Good luck with your hackathon!**

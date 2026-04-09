# AI Edge Agent - React Frontend

A modern, responsive React frontend for the AI Edge Agent system with authentication and task processing dashboard.

## Features

✨ **User Authentication**
- Sign up with username and password
- Secure login system
- Session management with localStorage
- Protected routes (Dashboard only accessible after login)

🎯 **Task Processing**
- Adjustable task size slider (10-100%)
- Run tasks and see results (EDGE/CLOUD decision)
- Display execution details

🖥️ **Device Status Monitoring**
- Real-time CPU usage
- Memory usage tracking
- System health status
- Refresh capability

🔧 **Model Management**
- Update AI model to latest version
- One-click model updates

## Project Structure

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Login.js           # Login page
│   │   ├── Signup.js          # Sign up page
│   │   ├── Dashboard.js       # Main dashboard (protected)
│   │   ├── Auth.css           # Auth pages styling
│   │   └── Dashboard.css      # Dashboard styling
│   ├── components/
│   │   ├── Navbar.js          # Navigation bar
│   │   └── Navbar.css         # Navbar styling
│   ├── context/
│   │   └── AuthContext.js     # Authentication context & hooks
│   ├── api.js                 # API integration layer
│   ├── App.js                 # Main app with routing
│   ├── App.css                # App styling
│   └── index.js               # React entry point
├── public/
│   └── index.html             # HTML template
├── package.json               # Dependencies
└── .env                       # Environment variables
```

## Installation

### Prerequisites
- Node.js (v14 or higher)
- npm or yarn

### Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure API URL** (optional)
   - Edit `.env` file to set your backend API URL
   - Default: `http://localhost:5000`
   ```env
   REACT_APP_API_URL=http://localhost:5000
   ```

4. **Start the development server**
   ```bash
   npm start
   ```

The app will open in your browser at `http://localhost:3000`

## Backend Requirements

Your Flask backend should provide the following APIs:

### Authentication APIs
```
POST /signup
- Input: { username, password }
- Response: { message: "User created successfully" }

POST /login
- Input: { username, password }
- Response: { message: "Login successful" }
```

### Task Processing APIs
```
POST /process
- Input: { task_size: number }
- Response: { decision: "EDGE" | "CLOUD", result: string, execution_time: number }

GET /status
- Response: { cpu_usage: number, memory_usage: number, status: "healthy" | "warning" }

POST /update
- Response: { message: "Model updated successfully" }
```

## Authentication Flow

1. **Sign Up**: User creates account → Username & password stored in database
2. **Login**: User enters credentials → Backend validates → User data stored in localStorage
3. **Dashboard**: Protected route checks localStorage for user data
4. **Logout**: Clears localStorage → Redirects to login

## Usage

### First Time Users

1. Go to **Sign Up** page
2. Create account with username and password
3. Redirected to **Login** page
4. Enter credentials to access **Dashboard**

### Dashboard Features

**Task Processing:**
- Adjust slider to set task size
- Click "Run Task" to process
- View decision (EDGE or CLOUD) and results

**Device Status:**
- Click "Refresh Status" to get latest metrics
- Visual bars show CPU and memory usage

**Model Management:**
- Click "Update Model" to update to latest version

### Logout

- Click "Logout" button in navbar
- Session cleared and redirected to login

## Environment Variables

Create a `.env` file in the root directory:

```env
# Backend API URL
REACT_APP_API_URL=http://localhost:5000
```

## Build for Production

```bash
npm run build
```

This creates an optimized build in the `build/` folder.

## Technologies Used

- **React 18** - UI library
- **React Router 6** - Client-side routing
- **Axios** - HTTP client
- **Context API** - State management
- **CSS3** - Styling (Gradient, Flexbox, Grid)

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Styling

The app features a modern design with:
- Purple gradient theme (#667eea and #764ba2)
- Responsive design (mobile, tablet, desktop)
- Smooth animations and transitions
- Clean, minimalist UI

## Error Handling

- API errors are caught and displayed to users
- Loading states prevent multiple submissions
- Form validation before submission
- Network error messages

## Troubleshooting

### "Failed to fetch device status"
- Ensure Flask backend is running
- Check API URL in `.env` file
- Verify `/status` endpoint is available

### Login fails
- Verify username and password are correct
- Check Flask backend `/login` endpoint
- Ensure backend database is initialized

### CORS errors
- Add CORS headers to Flask backend:
  ```python
  from flask_cors import CORS
  CORS(app)
  ```

## Performance

- Code splitting via React Router
- Lazy loading of routes
- Optimized CSS with gradients
- Efficient state management with Context API

## Future Enhancements

- [ ] Email notification system
- [ ] Advanced analytics dashboard
- [ ] Task history and logs
- [ ] User profile management
- [ ] Dark mode toggle
- [ ] Real-time WebSocket updates
- [ ] Advanced filtering and sorting

## License

MIT License - Feel free to use this in your hackathon!

## Support

For issues or questions, please check:
1. Backend API is running and accessible
2. Environment variables are correctly set
3. Browser console for error messages
4. Network tab for API request details

---

**Happy Hacking! 🚀**

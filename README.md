# GDG Backend Tasks API 🚀

A beginner-friendly FastAPI project for learning backend development fundamentals, created for Google Developer Group (GDG) Campus workshops.

## 📚 What You'll Learn

### 1. REST API Fundamentals
**REST** (Representational State Transfer) is an architectural style for building web APIs. It uses standard HTTP methods:
- **GET**: Retrieve data (like reading a book)
- **POST**: Create new data (like writing a new page)
- **PUT**: Update existing data (like editing a page)
- **DELETE**: Remove data (like tearing out a page)

### 2. CRUD Operations
**CRUD** stands for the four basic operations you can perform on data:
- **C**reate - Add new records
- **R**ead - Retrieve existing records
- **U**pdate - Modify existing records
- **D**elete - Remove records

### 3. External API Integration
Learn how to interact with third-party APIs to fetch data like weather information, quotes, jokes, and more!

## 🛠️ Technologies Used

- **Python 3.10+**: Modern, readable programming language
- **FastAPI**: Fast, modern web framework for building APIs
- **Uvicorn**: Lightning-fast ASGI server
- **Requests**: Simple HTTP library for calling external APIs
- **Pydantic**: Data validation using Python type hints

## 📁 Project Structure

```
gdg_on_campus_backend/
├── main.py              # Application entry point
├── models.py            # Data models (Task, TaskCreate, TaskUpdate)
├── routers/
│   ├── tasks.py         # CRUD endpoints for tasks
│   └── external.py      # External API integration endpoints
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher installed
- pip (Python package manager)
- A code editor (VS Code recommended)

### Installation Steps

1. **Clone or download this project** to your local machine

2. **Open a terminal** in the project directory

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

   Or simply:
   ```bash
   python main.py
   ```

5. **Open your browser** and visit:
   - API Root: http://localhost:8000
   - Interactive Docs: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc

## 📖 API Endpoints

### Task Management (CRUD)

#### 1. Get All Tasks
```bash
GET http://localhost:8000/tasks
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/tasks"
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Setup FastAPI",
    "description": "Install FastAPI and dependencies",
    "completed": true
  },
  {
    "id": 2,
    "title": "Learn REST APIs",
    "description": "Understand GET, POST, PUT, DELETE methods",
    "completed": false
  }
]
```

---

#### 2. Get Single Task
```bash
GET http://localhost:8000/tasks/{id}
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/tasks/1"
```

**Response:**
```json
{
  "id": 1,
  "title": "Setup FastAPI",
  "description": "Install FastAPI and dependencies",
  "completed": true
}
```

---

#### 3. Create New Task
```bash
POST http://localhost:8000/tasks
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Build a project\",\"description\":\"Create a FastAPI project\",\"completed\":false}"
```

**Request Body:**
```json
{
  "title": "Build a project",
  "description": "Create a FastAPI project",
  "completed": false
}
```

**Response:** (201 Created)
```json
{
  "id": 4,
  "title": "Build a project",
  "description": "Create a FastAPI project",
  "completed": false
}
```

---

#### 4. Update Task
```bash
PUT http://localhost:8000/tasks/{id}
```

**cURL Example:**
```bash
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d "{\"completed\":true}"
```

**Request Body:** (all fields optional)
```json
{
  "title": "Updated title",
  "completed": true
}
```

**Response:**
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Install FastAPI and dependencies",
  "completed": true
}
```

---

#### 5. Delete Task
```bash
DELETE http://localhost:8000/tasks/{id}
```

**cURL Example:**
```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

**Response:** 204 No Content (success, no body returned)

---

### External API Integration

#### 1. Get Random Quote
```bash
GET http://localhost:8000/external/quote
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/external/quote"
```

**Response:**
```json
{
  "quote": "The only way to do great work is to love what you do.",
  "author": "Steve Jobs",
  "source": "Quotable API"
}
```

---

#### 2. Get Random Joke
```bash
GET http://localhost:8000/external/joke
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/external/joke"
```

**Response:**
```json
{
  "setup": "Why do programmers prefer dark mode?",
  "punchline": "Because light attracts bugs!",
  "type": "programming",
  "source": "Official Joke API"
}
```

---

#### 3. Get Weather Information
```bash
GET http://localhost:8000/external/weather/{city}
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/external/weather/London"
```

**Response:**
```json
{
  "city": "London",
  "temperature_c": "15",
  "temperature_f": "59",
  "weather_desc": "Partly cloudy",
  "humidity": "72",
  "feels_like_c": "14",
  "source": "wttr.in"
}
```

---

#### 4. Get Random Dog Image
```bash
GET http://localhost:8000/external/dog-image
```

**cURL Example:**
```bash
curl -X GET "http://localhost:8000/external/dog-image"
```

**Response:**
```json
{
  "image_url": "https://images.dog.ceo/breeds/hound-afghan/n02088094_1003.jpg",
  "status": "success",
  "source": "Dog CEO API"
}
```

---

## 🧪 Testing with Postman

1. Open Postman
2. Import the collection or create requests manually:
   - Set the method (GET, POST, PUT, DELETE)
   - Enter the URL (e.g., `http://localhost:8000/tasks`)
   - For POST/PUT: Go to "Body" → "raw" → "JSON" and add your data
   - Click "Send"

## 🎓 Workshop Activities

### Activity 1: Understanding CRUD
1. Use the interactive docs at `/docs`
2. Try creating a new task
3. Update the task's completion status
4. Delete the task
5. Observe the HTTP status codes returned

### Activity 2: Explore External APIs
1. Call the `/external/quote` endpoint multiple times
2. Check weather for different cities
3. Get a random joke and share it with your team!

### Activity 3: Extend the API
Try adding your own features:
- Add a new field to the Task model (e.g., `due_date`, `priority`)
- Integrate a new external API (e.g., NASA API, Cat Facts API)
- Add filtering to get only completed/incomplete tasks
- Implement search functionality

## 🐛 Common Issues & Solutions

### Issue: "Port already in use"
**Solution:** Change the port in `main.py` or kill the process using port 8000

### Issue: "Module not found"
**Solution:** Make sure you installed all dependencies: `pip install -r requirements.txt`

### Issue: External API not responding
**Solution:** Check your internet connection and verify the external API is available

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Python Requests Library](https://requests.readthedocs.io/)
- [REST API Tutorial](https://restfulapi.net/)
- [HTTP Status Codes](https://httpstatuses.com/)

## 🤝 Contributing

This is a workshop project! Feel free to:
- Add new features
- Improve documentation
- Fix bugs
- Share your enhancements with the GDG community

## 📝 License

This project is created for educational purposes as part of GDG Campus workshops.
Feel free to use, modify, and share!

## 🎉 Happy Coding!

Questions? Reach out to your GDG Campus organizers or check the [GDG Community](https://gdg.community.dev/)

---

**Made with ❤️ for GDG Campus Workshop**

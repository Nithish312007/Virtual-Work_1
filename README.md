# 📝 QuickNote – Personal Notes Application

A simple and responsive full-stack web application that allows users to write, save, and view personal notes. Built using HTML, CSS, JavaScript, Python Flask, and SQLite.

## 🚀 Features

- ✍️ Create and write personal notes.
- 💾 Save notes to an SQLite database.
- 📋 Display all saved notes on the same page.
- 🔄 Automatically load previously saved notes.
- 🔒 Persistent data storage even after refreshing the page.
- 📱 Responsive and user-friendly interface.
- ⚡ Simple and fast application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| JavaScript | Client-side functionality |
| Python | Backend programming |
| Flask | Web framework and API |
| SQLite | Database storage |

## 📂 Project Structure

```text
QuickNote/
│
├── app.py
├── notes.db
│
└── templates/
    └── index.html
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd QuickNote
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## 🔄 Application Workflow

1. User enters a note in the text area.
2. JavaScript sends the note to the Flask backend using an HTTP POST request.
3. Python Flask processes the request.
4. The note is stored in the SQLite database.
5. The application retrieves saved notes using an HTTP GET request.
6. Saved notes are displayed on the same page.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Load the application |
| GET | `/api/notes` | Retrieve all saved notes |
| POST | `/api/notes` | Save a new note |

## 🎯 Project Objective

To understand full-stack web development, client-server communication, HTTP request-response flow, REST API integration, and basic database operations using Python Flask and SQLite.

## 📌 Future Improvements

- Edit existing notes.
- Delete notes.
- Add search functionality.
- Add user authentication.
- Organize notes into categories.

## 👨‍💻 Author

**V. Nithish**

B.E. Computer Science and Engineering Student

## 📄 License

This project is created for learning and educational purposes.

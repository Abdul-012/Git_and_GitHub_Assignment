# Git and GitHub Assignment – Flask To-Do Application

A beginner-level DevOps and Git assignment demonstrating Git version control, GitHub collaboration workflows, branch creation, merging, merge conflict resolution, a Flask web application, and MongoDB integration.

## 1. Project Overview

This project was developed as part of a practical Git and GitHub assignment.

The application is a simple To-Do web application built using Python Flask. It provides a web interface to enter To-Do details, an API endpoint to return JSON data, and a MongoDB connection to store submitted To-Do items.

The assignment also demonstrates practical Git and GitHub operations, including:

- Creating and cloning a GitHub repository.
- Configuring Git username and email.
- Creating and switching branches.
- Adding, committing, and pushing changes.
- Merging branches.
- Creating and resolving merge conflicts.
- Working with multiple feature branches.
- Using Git history and Git reset operations.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| Flask | Python web framework |
| HTML | Web page structure |
| CSS | Web page styling |
| MongoDB Atlas | Cloud database |
| PyMongo | Python library for MongoDB |
| Git | Version control |
| GitHub | Remote repository hosting |
| Ubuntu Linux | Development environment |

## 3. Repository Information

**GitHub Repository:**  
https://github.com/Abdul-012/Git_and_GitHub_Assignment

**Clone using SSH:**

```bash
git clone git@github.com:Abdul-012/Git_and_GitHub_Assignment.git
```

**Clone using HTTPS:**

```bash
git clone https://github.com/Abdul-012/Git_and_GitHub_Assignment.git
```

Move into the project directory:

```bash
cd Git_and_GitHub_Assignment
```

## 4. Project Structure

```text
Git_and_GitHub_Assignment/
│
├── app.py
├── data.json
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
```

### File Description

| File or Folder | Description |
|---|---|
| `app.py` | Main Flask application and API routes |
| `data.json` | JSON data returned by the API endpoint |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Specifies files Git should ignore |
| `.env.example` | Example environment variable configuration |
| `templates/` | Contains HTML templates |
| `templates/index.html` | To-Do application form |
| `static/` | Contains static files such as CSS |
| `static/style.css` | Application styling |
| `screenshots/` | Assignment screenshots and evidence |

The Python virtual environment (`venv/`) and actual `.env` file are not included in the repository.

## 5. Application Features

The application provides a To-Do form with the following five fields:

1. Item ID
2. Item UUID
3. Item Hash
4. Item Name
5. Item Description

It also provides:

- A Flask homepage.
- A JSON API endpoint.
- A MongoDB connection.
- An endpoint to submit To-Do items.
- A database health-check endpoint.

**Important implementation detail:** The current HTML form displays all five fields, but the current Flask POST endpoint reads and stores only `itemName`, `itemDescription`, and `createdAt` in MongoDB. Item ID, Item UUID, and Item Hash are not yet persisted by the backend.

## 6. MongoDB Configuration

The project uses MongoDB Atlas as its database service and PyMongo to connect Flask to MongoDB.

The application uses the following database and collection:

- Database: `todo_database`
- Collection: `todo_items`

### Step 1: Create a MongoDB Atlas Database

1. Create or sign in to a MongoDB Atlas account.
2. Create a database cluster.
3. Create a database user and password.
4. Configure the network access list to permit your development server to connect.
5. Copy the MongoDB connection URI.

### Step 2: Configure Environment Variables

The project contains an `.env.example` file with a placeholder configuration.

Create your own `.env` file:

```bash
cp .env.example .env
```

Open it:

```bash
nano .env
```

Add your actual MongoDB connection URI:

```env
MONGO_URI=mongodb+srv://<USERNAME>:<PASSWORD>@<CLUSTER>.mongodb.net/todo_database
```

Replace the placeholders with your own MongoDB Atlas connection details.

Save the file and restrict its permissions:

```bash
chmod 600 .env
```

**Security:** Never commit `.env` to GitHub. It contains credentials. The `.gitignore` file excludes it from version control. The `.env.example` file should contain placeholders only.

## 7. Installation and Setup

### Prerequisites

Install or have access to:

- Git
- Python 3
- pip
- MongoDB Atlas account

### Step 1: Clone the Repository

```bash
git clone git@github.com:Abdul-012/Git_and_GitHub_Assignment.git
```

### Step 2: Enter the Project Directory

```bash
cd Git_and_GitHub_Assignment
```

### Step 3: Create a Python Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate the Virtual Environment

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

The project dependencies are:

```text
Flask
pymongo
dnspython
python-dotenv
```

### Step 6: Configure MongoDB

Create and configure the `.env` file as explained in Section 6.

### Step 7: Run the Flask Application

```bash
python app.py
```

The application runs on port `5000`.

Open the application in your browser:

```text
http://127.0.0.1:5000
```

When running on a remote Ubuntu server, use an SSH tunnel or a properly configured web server to access it. Do not expose Flask's development server publicly.

## 8. Application Endpoints

The Flask application provides the following routes:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the To-Do application homepage |
| GET | `/api` | Returns the contents of `data.json` as JSON |
| POST | `/submittodoitem` | Accepts a To-Do submission and saves supported fields to MongoDB |
| GET | `/health` | Checks MongoDB connectivity |

### Homepage

```text
http://127.0.0.1:5000/
```

Displays the To-Do form.

### JSON API

```text
http://127.0.0.1:5000/api
```

Returns the JSON data from `data.json`.

### Submit To-Do Item

```text
POST /submittodoitem
```

The current backend expects these form fields:

- `itemName`
- `itemDescription`

Example request using curl:

```bash
curl -X POST http://127.0.0.1:5000/submittodoitem \
  -d "itemName=Learn Docker" \
  -d "itemDescription=Practice Docker commands"
```

A successful submission returns HTTP status `201`.

The current MongoDB document contains:

```json
{
  "itemName": "Learn Docker",
  "itemDescription": "Practice Docker commands",
  "createdAt": "UTC datetime"
}
```

The actual `createdAt` value is stored as a MongoDB date/time value.

### Database Health Check

```text
http://127.0.0.1:5000/health
```

The endpoint sends a ping command to MongoDB and returns the database connection status.

## 9. Git and GitHub Assignment Tasks

The project demonstrates the following Git and GitHub activities.

### Task 1: Repository Creation and Initial Application

- Created a GitHub repository.
- Generated and configured SSH authentication.
- Cloned the repository using SSH.
- Created the initial Flask application.
- Added project files.
- Created commits and pushed changes to GitHub.
- Practiced merging the development branch into `main`.

Important Git commands:

```bash
git clone <repository-url>
git status
git add .
git commit -m "Initial project commit"
git push origin main
```

### Task 2: Branch Creation and Merge Conflict Resolution

Created a separate branch named `Abdul-012_new` to update the JSON data.

The changes were committed separately. A different change was made to the same file on `main`, creating a merge conflict.

The conflict was resolved and the changes were merged.

Important Git commands:

```bash
git checkout -b Abdul-012_new

git add data.json
git commit -m "Update JSON data in new branch"

git checkout main

git merge Abdul-012_new
```

When a conflict occurs, inspect the affected file, select the correct content, remove conflict markers, and complete the merge.

Useful commands:

```bash
git status
git diff
git add data.json
git commit
```

### Task 3: Multiple Branches and Application Development

Created separate branches for frontend and backend development.

**`master_1` – Frontend Development**

- Developed the To-Do form.
- Added Item ID.
- Added Item UUID.
- Added Item Hash.
- Maintained separate commits for the field additions.

**`master_2` – Backend Development**

- Integrated MongoDB with Flask.
- Added the database connection.
- Added the To-Do submission endpoint.
- Added the health-check endpoint.
- Added Python dependencies.
- Added `.env.example`.

The changes from the development branches were merged into the main project.

Useful Git commands:

```bash
git checkout -b master_1
git checkout -b master_2

git add .
git commit -m "Add application feature"

git checkout main
git merge master_1
git merge master_2
```

The actual merge order and commit history can be inspected with Git log commands.

## 10. Important Git Commands Practiced

| Command | Purpose |
|---|---|
| `git init` | Initializes a Git repository |
| `git clone` | Downloads a remote repository |
| `git status` | Displays the working tree status |
| `git add .` | Stages changes |
| `git commit -m "message"` | Creates a commit |
| `git log` | Displays commit history |
| `git log --oneline` | Displays compact commit history |
| `git branch` | Lists local branches |
| `git branch -a` | Lists local and remote branches |
| `git checkout <branch>` | Switches branches |
| `git checkout -b <branch>` | Creates and switches to a branch |
| `git merge <branch>` | Merges a branch into the current branch |
| `git remote -v` | Displays remote repository URLs |
| `git push` | Uploads commits to a remote repository |
| `git pull` | Fetches and integrates remote changes |
| `git fetch` | Downloads remote updates without merging |
| `git diff` | Displays differences |
| `git stash` | Temporarily saves uncommitted changes |
| `git reset --soft` | Moves HEAD while keeping changes staged |
| `git rebase` | Reapplies commits on another base |
| `git restore` | Restores working-tree files |

## 11. Branch Overview

The repository uses the following development branches:

| Branch | Purpose |
|---|---|
| `main` | Main project branch containing the combined application |
| `Abdul-012` | Initial application development |
| `Abdul-012_new` | JSON changes and merge conflict practice |
| `master_1` | To-Do frontend and Item ID, UUID and Hash feature commits |
| `master_2` | MongoDB backend and supporting configuration |

The current `main` branch contains the five-field To-Do form and the Flask backend. The `master_1` branch preserves the frontend feature development commits, while `master_2` was used for backend development.

To view branches:

```bash
git branch -a
```

To view the commit history:

```bash
git log --oneline --graph --all
```

## 12. Screenshots and Assignment Evidence

The `screenshots/` directory contains screenshots captured during the assignment.

These screenshots provide evidence of activities such as:

- SSH authentication.
- Repository cloning.
- Project structure.
- Flask installation and application execution.
- API JSON output.
- Git configuration.
- Staging and commits.
- Branch creation.
- Push operations.
- Merge conflict creation and resolution.
- Frontend development.
- MongoDB connection.
- API submission.
- Branch merging.

## 13. Security and Best Practices

The project follows these basic security and version-control practices:

1. MongoDB credentials are stored in a local `.env` file.
2. The `.env` file is excluded from Git using `.gitignore`.
3. `.env.example` contains placeholder values only.
4. The Python virtual environment is excluded from Git.
5. Python cache files are excluded from Git.
6. Git branches are used to separate development work.

The `.gitignore` file contains:

```gitignore
venv/
__pycache__/
*.pyc
.env
```

**Additional security note:** The Flask application currently uses `debug=True` for development. Debug mode should be disabled before deployment. A production deployment should use a production-ready WSGI server and appropriate security configuration.

## 14. Future Improvements

The following improvements can be added to the project:

- Update the Flask backend to save Item ID, Item UUID, and Item Hash in MongoDB.
- Add a page to display saved To-Do items.
- Add update and delete functionality.
- Add input validation and improved error handling.
- Add automated tests.
- Add Docker support.
- Create a CI/CD pipeline using GitHub Actions.
- Deploy the application using AWS.

These are planned improvements and are not all implemented in the current project.

## 15. Learning Outcomes

Through this assignment, I practiced:

- Understanding Git and GitHub fundamentals.
- Creating and managing repositories.
- Working with SSH authentication.
- Managing multiple Git branches.
- Creating commits and pushing changes.
- Merging branches.
- Resolving merge conflicts.
- Understanding Git reset and rebase.
- Building a basic Flask application.
- Creating REST-style HTTP endpoints.
- Connecting a Python application to MongoDB Atlas.
- Managing application configuration using environment variables.
- Organizing project files and documentation.

## 16. Author and Repository

**GitHub Username:** Abdul-012

**Repository:**  
https://github.com/Abdul-012/Git_and_GitHub_Assignment

**Project:** Git and GitHub Assignment – Flask To-Do Application

---

**End of Project Documentation**

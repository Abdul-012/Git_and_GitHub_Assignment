# Git and GitHub Assignment

A practical DevOps learning project demonstrating Git and GitHub workflows through a Flask-based To-Do application with MongoDB integration.

**GitHub Repository:** [Git_and_GitHub_Assignment](https://github.com/Abdul-012/Git_and_GitHub_Assignment)

## 1. Project Overview

This project was developed to practise Git and GitHub concepts, including repository creation, SSH authentication, branching, committing, pushing, merging, conflict resolution, soft reset and rebase.

The application uses Python Flask for the backend, HTML and CSS for the frontend, and MongoDB Atlas for storing To-Do submissions.

## 2. Technologies Used

- Python
- Flask
- HTML5
- CSS3
- MongoDB Atlas
- PyMongo
- Git
- GitHub
- Ubuntu Linux

## 3. Project Structure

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
    └── Assignment screenshots
```

The `.env` file and virtual environment are intentionally excluded from Git.

## 4. Application Features

- Flask application with a homepage.
- To-Do form with Item ID, Item UUID, Item Hash, Item Name and Item Description fields.
- JSON data endpoint.
- MongoDB Atlas connection.
- POST endpoint for submitting To-Do items.
- Database health-check endpoint.

**Backend implementation note:** The current POST endpoint stores Item Name, Item Description and Created At in MongoDB. The Item ID, Item UUID and Item Hash fields are currently present in the frontend but are not yet persisted by the backend.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone git@github.com:Abdul-012/Git_and_GitHub_Assignment.git
cd Git_and_GitHub_Assignment
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MongoDB

Create a `.env` file in the project root:

```bash
nano .env
```

Add your MongoDB Atlas connection string:

```text
MONGO_URI=mongodb+srv://USERNAME:PASSWORD@CLUSTER.mongodb.net/todo_database
```

Replace the placeholders with your own MongoDB connection details.

Keep `.env` private. Never commit it to GitHub.

### Step 5: Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## 6. Application Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Displays the To-Do application |
| GET | `/api` | Returns JSON data from data.json |
| POST | `/submittodoitem` | Saves Item Name and Item Description in MongoDB |
| GET | `/health` | Checks MongoDB connectivity |

### Test MongoDB health

```bash
curl http://127.0.0.1:5000/health
```

Expected response:

```json
{
  "database": "connected"
}
```

### Test To-Do submission

```bash
curl -X POST http://127.0.0.1:5000/submittodoitem \
-H "Content-Type: application/x-www-form-urlencoded" \
--data-urlencode "itemName=Learn Docker" \
--data-urlencode "itemDescription=Complete Docker fundamentals"
```

A successful submission returns a success message and the MongoDB inserted document ID.

## 7. Git and GitHub Assignment Tasks

The following Git operations were practised during the assignment.

### Task 1: Repository creation and initial push

- Created a GitHub repository.
- Generated and configured SSH authentication.
- Cloned the repository.
- Created the `Abdul-012` branch.
- Added the initial Flask application.
- Committed and pushed the changes.
- Merged `Abdul-012` into `main`.

### Task 2: Branching and merge conflict resolution

- Created the `Abdul-012_new` branch.
- Updated `data.json` in the new branch.
- Made a different update to `data.json` in `main`.
- Merged the branches.
- Resolved the conflict by accepting the incoming branch version.
- Committed and pushed the merge.

### Task 3: Frontend and backend development

Created two branches:

- `master_1` — To-Do frontend.
- `master_2` — MongoDB backend.

Developed the To-Do form and implemented the MongoDB submission endpoint. Both branches were merged into `main`.

### Task 4: Separate commits

Added the following frontend fields through individual commits:

1. Item ID
2. Item UUID
3. Item Hash

### Task 5: Git reset and rebase

Practised the following commands:

```bash
git reset --soft <commit-id>
git rebase main master_1
```

The soft reset moved the local `main` branch back to the Item ID commit while retaining subsequent changes for recommitting.

The rebase replayed the Item UUID and Item Hash commits on top of the updated `main`, preserving their separate commit history.

Because the branch histories were rewritten, the updated branches were pushed using:

```bash
git push --force-with-lease origin main
git push --force-with-lease origin master_1
```

Backup branches were created before rewriting history.

## 8. Important Git Commands Practised

| Command | Purpose |
|---|---|
| `git status` | Check working-tree status |
| `git add .` | Stage changes |
| `git commit -m "message"` | Create a commit |
| `git log --oneline` | View commit history |
| `git branch` | List local branches |
| `git checkout branch` | Switch branches |
| `git merge branch` | Merge another branch |
| `git push origin branch` | Push a branch |
| `git pull origin branch` | Pull remote changes |
| `git fetch origin` | Fetch remote updates |
| `git reset --soft <commit>` | Move HEAD while retaining staged changes |
| `git rebase main master_1` | Rebase master_1 onto main |
| `git push --force-with-lease` | Safely update a rewritten remote branch |

## 9. Security

- MongoDB credentials are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- `.env.example` contains placeholder values only.
- The virtual environment and Python cache files are excluded from Git.
- Never upload passwords, database credentials or private keys to GitHub.

## 10. Screenshots and Evidence

The `screenshots/` directory contains evidence of the assignment work, including:

- SSH authentication
- Repository cloning
- Project setup
- Flask application execution
- Git commits and pushes
- Branch creation
- Merge conflict resolution
- MongoDB connectivity
- To-Do submission
- Branch merging
- Item ID, UUID and Hash changes
- Git reset and rebase

## 11. GitHub Repository

**Repository URL:**

https://github.com/Abdul-012/Git_and_GitHub_Assignment

The `main` branch contains the application backend and Item ID version. The rebased `master_1` branch contains the additional Item UUID and Item Hash frontend commits.

## 12. Learning Outcomes

Through this assignment, practical experience was gained in:

- Git repository management.
- GitHub SSH authentication.
- Branching and merging.
- Merge conflict resolution.
- Separate commits for individual changes.
- MongoDB integration with Flask.
- Git soft reset and rebase.
- Remote branch synchronization.
- Maintaining backup branches during history rewriting.

---

**Project:** Git and GitHub Assignment  
**Repository:** Abdul-012/Git_and_GitHub_Assignment

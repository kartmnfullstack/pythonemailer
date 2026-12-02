                                                            Python Bulk Emailer Automation via CLI

An interactive CLI tool built in Python to load CSV files and automate bulk email sending. Built as a portfolio project to demonstrate modular architecture, local persistence, testing, and containerisation.

Portfolio: karthickfreelancing.com

Developer: Karthick

🚀 Features 🚀

Core Logic
Interactive CLI: Guides file selection and email workflows safely through prompts.

Root Directory Discovery: Scans the project root and lists available CSV files ready for use.

SQLite Persistence: Programmatically inserts, queries, and deletes recipient/campaign records.

Architecture & Separation of Concerns
Modular Functions: Breaks workflows into clear, reusable functions rather than dense one-liners.

File-per-Responsibility Layout: Keeps CLI prompts, file discovery, database operations, and email dispatch separated across dedicated modules.

DevOps & Reliability
Docker Support: Containerised setup for consistent local runs and easier deployment.

Automated Testing: Includes unit and integration tests covering database operations and CLI flows.

💼 Prerequisites 💼
Make sure the following tools are installed before you start:

Python: 3.10 or higher

pip & venv

Git

Docker Desktop (optional, for running in containers)

✏️ Installation & Setup ✏️

1. Clone the Repository
Bash
git clone <your-repository-url>
cd <project-directory>
2. Set Up a Virtual Environment (Local Run)
Isolate project dependencies using a virtual environment.

macOS / Linux:

Bash
python3 -m venv venv
source venv/bin/activate
Windows:

Bash
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
Bash
pip install --upgrade pip
pip install -r requirements.txt

⚒️ Working with Docker ⚒️
Use Docker Compose to build and run the application in an isolated container.

Build and start in detached mode:

Bash
docker compose up -d --build
Stop and remove containers:

Bash
docker compose down

🧪 Running Tests 🧪
Run the unit and integration test suite with pytest:

Bash
pytest

⚙️ License ⚙️
This project is licensed under the MIT License. See the LICENSE file for details.
# AI-Powered Personal Finance Tracker

## Overview
The AI-Powered Personal Finance Tracker is a comprehensive application designed to help individuals manage their finances more effectively. It leverages AI to provide insightful financial analysis, helping users make informed decisions about their spending habits. This application is ideal for anyone looking to gain better control over their finances, set budget goals, and track their transactions. With an intuitive interface and robust backend, users can easily monitor their financial health and receive AI-driven insights to optimize their spending.

## Features
- **User Management**: Securely manage user accounts with unique email identification and password hashing.
- **Transaction Tracking**: Record and view detailed transaction histories categorized by user and type.
- **Budget Management**: Set and update budget limits for various spending categories, with real-time tracking of current spending.
- **AI Insights**: Receive AI-driven insights to help optimize financial decisions and spending habits.
- **Responsive Dashboard**: Access a centralized dashboard to view financial summaries and insights.
- **Static and Dynamic Content**: Seamlessly integrated static files and dynamic content for enhanced user experience.
- **RESTful API**: Comprehensive API endpoints for accessing and managing user data, transactions, and budgets.

## Tech Stack
| Component      | Technology      |
|----------------|-----------------|
| Backend        | FastAPI         |
| Frontend       | HTML/CSS/JS     |
| Database       | SQLite          |
| ORM            | SQLAlchemy      |
| API Documentation | Pydantic     |
| Web Server     | Uvicorn         |

## Architecture
The application follows a modular architecture, with a clear separation between the backend and frontend components. The backend, built with FastAPI, handles API requests, database interactions, and business logic. The frontend serves static HTML templates styled with CSS and enhanced with JavaScript for dynamic interactions.

```mermaid
flowchart TD
    A[User Interface] -->|HTTP Requests| B[FastAPI Backend]
    B -->|SQL Queries| C[SQLite Database]
    B --> D[HTML Templates]
    D --> A
```

## Getting Started

### Prerequisites
- Python 3.11+
- pip (Python package manager)
- Docker (optional for containerized deployment)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/ai-powered-personal-finance-tracker-auto.git
   cd ai-powered-personal-finance-tracker-auto
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
1. Start the FastAPI application:
   ```bash
   uvicorn app:app --reload
   ```
2. Open your web browser and visit `http://localhost:8000` to access the application.

## API Endpoints
| Method | Path                   | Description                           |
|--------|------------------------|---------------------------------------|
| GET    | /                      | Returns the dashboard HTML page       |
| GET    | /transactions          | Returns the transactions HTML page    |
| GET    | /budget                | Returns the budget HTML page          |
| GET    | /insights              | Returns the insights HTML page        |
| GET    | /profile               | Returns the profile HTML page         |
| GET    | /api/users/{user_id}   | Retrieves a specific user's details   |
| POST   | /api/transactions      | Creates a new transaction             |
| GET    | /api/transactions      | Retrieves all transactions for a user |
| PUT    | /api/budget            | Updates a user's budget information   |
| GET    | /api/insights          | Provides AI-driven financial insights |

## Project Structure
```
.
├── Dockerfile             # Docker configuration file
├── app.py                 # Main application file with FastAPI setup
├── requirements.txt       # Python dependencies
├── start.sh               # Shell script to start the application
├── static                 # Directory for static files
│   ├── css
│   │   └── style.css      # Main stylesheet
│   └── js
│       └── main.js        # Main JavaScript file
├── templates              # Directory for HTML templates
│   ├── budget.html        # Budget management page
│   ├── dashboard.html     # Main dashboard page
│   ├── insights.html      # AI insights page
│   ├── profile.html       # User profile page
│   └── transactions.html  # Transactions page
└── finance_tracker.db     # SQLite database file (auto-generated)
```

## Screenshots
![Dashboard Screenshot](screenshots/dashboard.png)
![Transactions Screenshot](screenshots/transactions.png)

## Docker Deployment
1. Build the Docker image:
   ```bash
   docker build -t finance-tracker .
   ```
2. Run the Docker container:
   ```bash
   docker run -d -p 8000:8000 finance-tracker
   ```
3. Visit `http://localhost:8000` in your web browser.

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request for any enhancements or bug fixes. Ensure that your code adheres to the project's coding standards and includes appropriate tests.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more information.

---
Built with Python and FastAPI.
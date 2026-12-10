# PlayBuddy | Less Scrolling. More Playing.

**PlayBuddy** is a full-stack sports networking and meetup platform that connects athletes and recreational players based on their interests, skill levels and location.

Instead of struggling to find people to play with, users can discover compatible players, build connections, organize sports meetups and share experiences.

The platform combines a React frontend, FastAPI backend, PostgreSQL database and AI-powered features to make finding sports buddies easier.

### Live Demo

**[Launch PlayBuddy](https://playbuddy-frontend.onrender.com/)**

**[GitHub Repository](https://github.com/KavyaSriMalleboina/_PlayBuddy_)**

**[Backend API Documentation](https://playbuddy-backend.onrender.com/docs)**

---

## FEATURES

### 1. Authentication & Player Profiles
- User registration and login.
- Secure password hashing using Argon2.
- JWT-based authentication using HTTP-only cookies.
- Personalized player profiles.
- Manage sports interests and playing levels.
- Store location and personal information.

### 2. Player Discovery
- Explore other registered players.
- Search and filter players based on sports and location.
- Discover people with similar sporting interests.
- View compatible players through personalized recommendations.

### 3. AI-Powered Player Recommendations
A recommendation system that calculates player compatibility using cosine similarity and feature-based scoring.

Matching considers:
- Sports compatibility.
- Location similarity.
- Skill-level compatibility.
- Age compatibility.

Each feature contributes to a weighted similarity score to rank potential sports buddies.

### 4. Connection Management
- Send connection requests.
- Accept or decline incoming requests.
- Manage pending connections.
- Establish mutual connections.
- Prevent duplicate connection relationships.

### 5. Sports Meetups
- Create public and private meetups.
- Invite connected players.
- Track invitations and participation responses.
- Manage meetup participants.
- Confirm meetup outcomes through participant responses.
- Maintain meetup history.

### 6. Reviews & AI Sentiment Analysis
- Submit player reviews after completing a meetup together.
- Restrict reviews to eligible participants.
- Prevent duplicate reviews between the same pair of users.
- Analyze review comments using Google's Gemini API.
- Automatically classify reviews as positive, negative or neutral.

---

## TECH STACK

### Frontend
- React 19
- JavaScript
- Vite
- React Router
- CSS3

### Backend
- Python
- FastAPI
- SQLAlchemy 2.0
- Pydantic
- REST APIs

### Database
- PostgreSQL

### Authentication & Security
- JWT
- PyJWT
- Argon2 password hashing
- HTTP-only cookies
- CORS configuration

### AI & Machine Learning
- Scikit-learn
- Cosine Similarity
- Google Gemini API
- LangChain Google GenAI integration

### Deployment & Tools
- Git & GitHub
- Render
- Neon PostgreSQL

---

## SYSTEM ARCHITECTURE

```text
              React Frontend
                    |
                    |
              REST API Calls
                    |
                    v
             FastAPI Backend
                    |
          ----------------------
          |          |         |
          v          v         v
       Auth      Business     AI Services
                  Logic       |
          |          |        |
          |          |     Gemini API
          |          |
          |       Matching
          |       Algorithm
          |          |
          ----------------------
                    |
                    v
             PostgreSQL
               (Neon)
```

---

## PROJECT STRUCTURE

```text
PlayBuddy/
│
├── backend/
│   └── app/
│       ├── core/
│       │   ├── config.py
│       │   ├── security.py
│       │   └── dependencies.py
│       │
│       ├── db/
│       │
│       ├── models/
│       │
│       ├── schemas/
│       │
│       ├── routes/
│       │
│       ├── services/
│       │
│       └── main.py
│
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── services/
│       ├── session/
│       └── styles/
│
├── ml/
│   ├── recommendation/
│   └── sentiment/
│
├── .env.example
├── docker-compose.yml
└── README.md
```

---

## LOCAL SETUP

### Prerequisites

- Python 3.11+
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/KavyaSriMalleboina/_PlayBuddy_.git

cd _PlayBuddy_
```

### 2. Backend Setup

Navigate to the backend application:

```bash
cd backend/app
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r ../requirements.txt
```

Configure the `.env` file in the project root using `.env.example`.

Required environment variables:

```env
DB_URL=your_postgresql_connection_string

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

GEMINI_MODEL=your_gemini_model
GEMINI_API_KEY=your_gemini_api_key
```

Configure the database and populate the supported sports in the sports table.

Start the backend:

```bash
uvicorn main:app --reload --port 8000
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file:

```env
VITE_API_BASE_URL=http://localhost:8000/
```

Start the frontend:

```bash
npm run dev
```

Open the application at:

```text
http://localhost:5173
```

---

## DEPLOYMENT

PlayBuddy is deployed using:

| Component | Platform |
|---|---|
| Frontend | Render |
| Backend | Render |
| PostgreSQL Database | Neon |
| AI Sentiment Analysis | Google Gemini API |

The frontend communicates with the FastAPI backend through REST APIs, while PostgreSQL handles persistent application data.

---

## FUTURE IMPROVEMENTS

- Enhanced player recommendation algorithms.
- Improved public player profiles.
- In-app messaging between connected players.
- Further improvements to meetup coordination.
- Additional AI-powered personalization.

---

## CONNECT

**Developer:** Kavya Sri Malleboina

- GitHub: https://github.com/KavyaSriMalleboina
- Project Repository: https://github.com/KavyaSriMalleboina/_PlayBuddy_
- Live Application: https://playbuddy-frontend.onrender.com/

---

**PlayBuddy | Less Scrolling. More Playing.**
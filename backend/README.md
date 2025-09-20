# AI Quiz Platform - MVP Backend

This is the MVP backend for the AI Quiz Platform, implementing Phase 1 of the development plan.

## Features Implemented

### ✅ Phase 1 MVP Features
- **Basic FastAPI Backend**: Core application structure
- **PostgreSQL Database**: 5 core tables (users, knowledge_bases, topics, questions, user_progress)
- **JWT Authentication**: User registration and login
- **SuperMemo Algorithm**: SM-2 implementation for spaced repetition
- **OpenAI Integration**: Question generation and explanations
- **Core API Endpoints**: Authentication, learning, and AI endpoints

## Project Structure

```
backend/
├── app/
│   ├── core/           # Core configuration and database
│   ├── models/         # Database models
│   ├── schemas/        # Pydantic schemas
│   ├── services/       # Business logic services
│   ├── algorithms/     # SuperMemo algorithm
│   └── api/           # API endpoints
├── alembic/           # Database migrations
├── requirements.txt   # Python dependencies
├── main.py           # FastAPI application entry point
└── README.md         # This file
```

## Setup Instructions

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Environment Configuration
Copy the environment template and configure your settings:
```bash
cp env.example .env
```

Edit `.env` with your configuration:
```bash
# Database Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/aiquiz_mvp

# Security
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key-here

# Application Settings
DEBUG=True
ENVIRONMENT=development
```

### 3. Database Setup
Create a PostgreSQL database and run migrations:
```bash
# Create database
createdb aiquiz_mvp

# Run migrations (if using Alembic)
alembic upgrade head
```

### 4. Run the Application
```bash
# Development
uvicorn main:app --reload

# Production
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user info

### Learning
- `GET /api/v1/learn/due-questions` - Get questions due for review
- `POST /api/v1/learn/answer` - Submit answer and update progress
- `GET /api/v1/learn/progress/{topic_id}` - Get user progress for topic
- `GET /api/v1/learn/progress` - Get overall user progress

### AI Integration
- `POST /api/v1/ai/generate-questions` - Generate questions using AI
- `POST /api/v1/ai/generate-explanation` - Generate personalized explanations
- `POST /api/v1/ai/improve-question` - Improve existing questions

## Database Schema

### Core Tables
1. **users** - User accounts and authentication
2. **knowledge_bases** - Learning content organization
3. **topics** - Specific learning topics
4. **questions** - Quiz questions and answers
5. **user_progress** - SuperMemo progress tracking

## SuperMemo Algorithm

The backend implements the SuperMemo SM-2 algorithm for spaced repetition:

- **Quality Rating**: 0-5 scale for user responses
- **Ease Factor**: Adjusts based on performance
- **Intervals**: Calculates next review dates
- **Progress Tracking**: Stores learning history

## AI Integration

### OpenAI Features
- **Question Generation**: Create questions for any topic
- **Explanation Generation**: Personalized explanations
- **Question Improvement**: Enhance existing questions

### Usage Example
```python
# Generate questions
POST /api/v1/ai/generate-questions
{
    "topic": "Python Programming",
    "difficulty": "intermediate",
    "count": 5
}
```

## Development

### Running Tests
```bash
pytest
```

### Database Migrations
```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

### Code Formatting
```bash
black .
isort .
```

## Next Steps

This MVP implements Phase 1 of the development plan. Future phases will add:

- **Phase 2**: Web frontend and content management
- **Phase 3**: Mobile app and testing
- **Post-MVP**: Advanced features and scaling

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Health Check

Test the API health:
```bash
curl http://localhost:8000/health
```

Response: `{"status": "healthy"}` 
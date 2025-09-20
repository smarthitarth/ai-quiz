# API Documentation - AI Quiz Platform

## Overview

The AI Quiz Platform API provides RESTful endpoints for managing learning content, user progress, and AI-powered features. The API follows REST principles and uses JSON for data exchange.

**Base URL**: `https://api.aiquiz.com/v1`

**Authentication**: Bearer Token (JWT)

## Authentication

### Login
```http
POST /auth/login
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 900,
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "username": "john_doe",
    "role": "student",
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

### Register
```http
POST /auth/register
```

**Request Body:**
```json
{
  "email": "newuser@example.com",
  "username": "new_user",
  "password": "securepassword123",
  "role": "student"
}
```

**Response:**
```json
{
  "message": "Registration successful. Please check your email for verification.",
  "user_id": "uuid"
}
```

### Refresh Token
```http
POST /auth/refresh
```

**Request Body:**
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 900
}
```

## Knowledge Bases

### List Knowledge Bases
```http
GET /knowledge-bases
```

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 20)
- `search` (optional): Search term
- `public` (optional): Filter by public/private (true/false)

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "name": "Mathematics Fundamentals",
      "description": "Core mathematical concepts and principles",
      "owner_id": "uuid",
      "organization_id": "uuid",
      "is_public": true,
      "topic_count": 15,
      "question_count": 250,
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 45,
    "pages": 3
  }
}
```

### Create Knowledge Base
```http
POST /knowledge-bases
```

**Request Body:**
```json
{
  "name": "Advanced Physics",
  "description": "Advanced physics concepts and theories",
  "is_public": false,
  "organization_id": "uuid"
}
```

**Response:**
```json
{
  "id": "uuid",
  "name": "Advanced Physics",
  "description": "Advanced physics concepts and theories",
  "owner_id": "uuid",
  "organization_id": "uuid",
  "is_public": false,
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Get Knowledge Base
```http
GET /knowledge-bases/{id}
```

**Response:**
```json
{
  "id": "uuid",
  "name": "Advanced Physics",
  "description": "Advanced physics concepts and theories",
  "owner_id": "uuid",
  "organization_id": "uuid",
  "is_public": false,
  "topics": [
    {
      "id": "uuid",
      "name": "Quantum Mechanics",
      "description": "Fundamental principles of quantum mechanics",
      "difficulty_level": "advanced",
      "question_count": 50
    }
  ],
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

## Topics

### List Topics
```http
GET /knowledge-bases/{kb_id}/topics
```

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 20)
- `difficulty` (optional): Filter by difficulty level

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "name": "Quantum Mechanics",
      "description": "Fundamental principles of quantum mechanics",
      "difficulty_level": "advanced",
      "question_count": 50,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 15,
    "pages": 1
  }
}
```

### Create Topic
```http
POST /knowledge-bases/{kb_id}/topics
```

**Request Body:**
```json
{
  "name": "Thermodynamics",
  "description": "Laws of thermodynamics and heat transfer",
  "difficulty_level": "intermediate"
}
```

**Response:**
```json
{
  "id": "uuid",
  "name": "Thermodynamics",
  "description": "Laws of thermodynamics and heat transfer",
  "difficulty_level": "intermediate",
  "created_at": "2024-01-15T10:30:00Z"
}
```

## Questions

### List Questions
```http
GET /topics/{topic_id}/questions
```

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 20)
- `difficulty` (optional): Filter by difficulty level
- `type` (optional): Filter by question type

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "question_text": "What is the first law of thermodynamics?",
      "options": [
        "Energy cannot be created or destroyed",
        "Entropy always increases",
        "Temperature flows from hot to cold",
        "Pressure equals force over area"
      ],
      "correct_answer": 0,
      "explanation": "The first law of thermodynamics states that energy cannot be created or destroyed, only transformed from one form to another.",
      "difficulty_level": "intermediate",
      "bloom_level": "comprehension",
      "created_by": "uuid",
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 50,
    "pages": 3
  }
}
```

### Create Question
```http
POST /topics/{topic_id}/questions
```

**Request Body:**
```json
{
  "question_text": "What is the second law of thermodynamics?",
  "options": [
    "Energy cannot be created or destroyed",
    "Entropy always increases in isolated systems",
    "Temperature flows from hot to cold",
    "Pressure equals force over area"
  ],
  "correct_answer": 1,
  "explanation": "The second law of thermodynamics states that entropy always increases in isolated systems.",
  "difficulty_level": "intermediate",
  "bloom_level": "comprehension"
}
```

**Response:**
```json
{
  "id": "uuid",
  "question_text": "What is the second law of thermodynamics?",
  "options": [
    "Energy cannot be created or destroyed",
    "Entropy always increases in isolated systems",
    "Temperature flows from hot to cold",
    "Pressure equals force over area"
  ],
  "correct_answer": 1,
  "explanation": "The second law of thermodynamics states that entropy always increases in isolated systems.",
  "difficulty_level": "intermediate",
  "bloom_level": "comprehension",
  "created_by": "uuid",
  "created_at": "2024-01-15T10:30:00Z"
}
```

## Learning Engine

### Get Due Questions
```http
GET /learn/due-questions
```

**Query Parameters:**
- `topic_id` (optional): Filter by specific topic
- `limit` (optional): Number of questions (default: 10)

**Response:**
```json
{
  "questions": [
    {
      "id": "uuid",
      "question_text": "What is the first law of thermodynamics?",
      "options": [
        "Energy cannot be created or destroyed",
        "Entropy always increases",
        "Temperature flows from hot to cold",
        "Pressure equals force over area"
      ],
      "topic": {
        "id": "uuid",
        "name": "Thermodynamics"
      },
      "progress": {
        "ease_factor": 2.5,
        "interval": 6,
        "repetitions": 2,
        "next_review_date": "2024-01-21T00:00:00Z"
      }
    }
  ],
  "total_due": 15,
  "session_id": "uuid"
}
```

### Submit Answer
```http
POST /learn/answer
```

**Request Body:**
```json
{
  "question_id": "uuid",
  "selected_answer": 0,
  "quality_rating": 4,
  "response_time": 1500,
  "confidence_level": 3,
  "session_id": "uuid"
}
```

**Response:**
```json
{
  "correct": true,
  "explanation": "Correct! The first law of thermodynamics states that energy cannot be created or destroyed, only transformed from one form to another.",
  "progress": {
    "ease_factor": 2.6,
    "interval": 15,
    "repetitions": 3,
    "next_review_date": "2024-01-30T00:00:00Z"
  },
  "ai_explanation": "Great job! You correctly identified the first law of thermodynamics. This fundamental principle is crucial for understanding energy conservation in physical systems. Remember: energy can change forms (kinetic to potential, heat to work, etc.) but the total amount remains constant in an isolated system.",
  "session_progress": {
    "questions_answered": 5,
    "correct_answers": 4,
    "accuracy": 0.8
  }
}
```

### Get Learning Progress
```http
GET /learn/progress/{topic_id}
```

**Response:**
```json
{
  "topic_id": "uuid",
  "topic_name": "Thermodynamics",
  "total_questions": 50,
  "questions_learned": 35,
  "mastery_level": 0.7,
  "average_ease_factor": 2.3,
  "streak_days": 12,
  "last_study_date": "2024-01-15T10:30:00Z",
  "progress_chart": [
    {
      "date": "2024-01-10",
      "questions_reviewed": 10,
      "accuracy": 0.8
    },
    {
      "date": "2024-01-11",
      "questions_reviewed": 8,
      "accuracy": 0.75
    }
  ]
}
```

## AI Integration

### Generate Questions
```http
POST /ai/generate-questions
```

**Request Body:**
```json
{
  "topic": "Quantum Mechanics",
  "difficulty": "intermediate",
  "count": 10,
  "question_types": ["multiple_choice"],
  "bloom_levels": ["comprehension", "application"]
}
```

**Response:**
```json
{
  "questions": [
    {
      "question_text": "What is the Heisenberg uncertainty principle?",
      "options": [
        "Position and momentum cannot be known simultaneously",
        "Energy and time cannot be measured together",
        "Wave and particle nature are mutually exclusive",
        "All of the above"
      ],
      "correct_answer": 3,
      "explanation": "The Heisenberg uncertainty principle states that certain pairs of physical properties cannot be known simultaneously with arbitrary precision.",
      "bloom_level": "comprehension",
      "difficulty_level": "intermediate"
    }
  ],
  "generation_cost": 0.15,
  "processing_time": 2.3
}
```

### Generate Explanation
```http
POST /ai/generate-explanation
```

**Request Body:**
```json
{
  "question": "What is the first law of thermodynamics?",
  "user_answer": "Energy cannot be created or destroyed",
  "correct_answer": "Energy cannot be created or destroyed",
  "is_correct": true,
  "user_learning_style": "visual"
}
```

**Response:**
```json
{
  "explanation": "Excellent! You correctly identified the first law of thermodynamics. This fundamental principle is like a cosmic accounting system - energy can change forms (like water turning to steam) but the total amount stays the same. Think of it as nature's way of keeping the books balanced!",
  "memory_hook": "Remember: Energy is like money - you can spend it, save it, or convert it, but you can't create or destroy it!",
  "related_concepts": ["conservation of energy", "energy transformation", "work and heat"],
  "generation_cost": 0.05
}
```

### Improve Question
```http
POST /ai/improve-question
```

**Request Body:**
```json
{
  "question_text": "What is energy?",
  "options": [
    "The ability to do work",
    "A type of force",
    "A form of matter",
    "A measurement unit"
  ],
  "correct_answer": 0,
  "current_difficulty": "beginner"
}
```

**Response:**
```json
{
  "improved_question": {
    "question_text": "Which of the following best defines energy in physics?",
    "options": [
      "The capacity to do work or cause change",
      "A force applied to an object",
      "A fundamental particle of matter",
      "A unit of measurement"
    ],
    "correct_answer": 0,
    "explanation": "Energy is defined as the capacity to do work or cause change. This includes kinetic energy (motion), potential energy (position), thermal energy (heat), and many other forms.",
    "difficulty_level": "intermediate",
    "bloom_level": "comprehension"
  },
  "improvements": [
    "Clarified the context (physics)",
    "Made the correct answer more precise",
    "Improved distractors to be more plausible",
    "Added comprehensive explanation"
  ]
}
```

## Analytics

### Get User Analytics
```http
GET /analytics/user/{user_id}
```

**Query Parameters:**
- `start_date` (optional): Start date for analytics
- `end_date` (optional): End date for analytics
- `topic_id` (optional): Filter by specific topic

**Response:**
```json
{
  "user_id": "uuid",
  "period": {
    "start_date": "2024-01-01",
    "end_date": "2024-01-15"
  },
  "overview": {
    "total_study_time": 3600,
    "questions_answered": 150,
    "correct_answers": 120,
    "accuracy": 0.8,
    "streak_days": 12,
    "topics_studied": 8
  },
  "learning_velocity": {
    "questions_per_day": 10,
    "accuracy_trend": 0.05,
    "study_time_trend": 0.1
  },
  "topic_performance": [
    {
      "topic_id": "uuid",
      "topic_name": "Thermodynamics",
      "questions_answered": 50,
      "accuracy": 0.85,
      "mastery_level": 0.7,
      "last_study_date": "2024-01-15T10:30:00Z"
    }
  ],
  "study_patterns": {
    "preferred_time": "18:00-20:00",
    "average_session_length": 25,
    "most_active_days": ["Monday", "Wednesday", "Friday"]
  }
}
```

### Get Topic Analytics
```http
GET /analytics/topic/{topic_id}
```

**Response:**
```json
{
  "topic_id": "uuid",
  "topic_name": "Thermodynamics",
  "overview": {
    "total_users": 150,
    "total_questions": 50,
    "average_accuracy": 0.75,
    "average_mastery": 0.6,
    "completion_rate": 0.8
  },
  "question_effectiveness": [
    {
      "question_id": "uuid",
      "question_text": "What is the first law of thermodynamics?",
      "attempts": 120,
      "correct_attempts": 95,
      "effectiveness_score": 0.79,
      "difficulty_rating": 0.3
    }
  ],
  "user_progress": {
    "beginner_users": 45,
    "intermediate_users": 75,
    "advanced_users": 30,
    "average_completion_time": 14
  },
  "learning_insights": {
    "most_difficult_concepts": ["entropy", "carnot_cycle"],
    "common_misconceptions": ["energy vs force", "heat vs temperature"],
    "recommended_improvements": ["add_visual_aids", "include_practical_examples"]
  }
}
```

## Error Responses

### Standard Error Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request data",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ],
    "timestamp": "2024-01-15T10:30:00Z",
    "request_id": "req_123456"
  }
}
```

### Common Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `AUTHENTICATION_FAILED` | 401 | Invalid or expired token |
| `PERMISSION_DENIED` | 403 | Insufficient permissions |
| `RESOURCE_NOT_FOUND` | 404 | Requested resource not found |
| `VALIDATION_ERROR` | 422 | Invalid request data |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Internal server error |

## Rate Limiting

The API implements rate limiting to ensure fair usage:

- **Authentication endpoints**: 10 requests per minute
- **Question generation**: 5 requests per minute
- **General endpoints**: 100 requests per minute per user

Rate limit headers are included in responses:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642234567
```

## WebSocket Events

### Connection
```javascript
const ws = new WebSocket('wss://api.aiquiz.com/v1/ws');

ws.onopen = () => {
  // Send authentication
  ws.send(JSON.stringify({
    type: 'auth',
    token: 'your_jwt_token'
  }));
};
```

### Event Types

#### Learning Session Events
```json
{
  "type": "session_started",
  "data": {
    "session_id": "uuid",
    "topic_id": "uuid",
    "question_count": 10
  }
}
```

```json
{
  "type": "question_answered",
  "data": {
    "session_id": "uuid",
    "question_id": "uuid",
    "correct": true,
    "progress": {
      "questions_answered": 5,
      "correct_answers": 4
    }
  }
}
```

#### Real-time Analytics
```json
{
  "type": "progress_updated",
  "data": {
    "user_id": "uuid",
    "topic_id": "uuid",
    "mastery_level": 0.75,
    "questions_remaining": 15
  }
}
```

## SDKs and Libraries

### Python SDK
```python
from aiquiz import AIQuizClient

client = AIQuizClient(api_key="your_api_key")

# Get due questions
questions = client.get_due_questions(topic_id="uuid")

# Submit answer
result = client.submit_answer(
    question_id="uuid",
    selected_answer=0,
    quality_rating=4
)
```

### JavaScript SDK
```javascript
import { AIQuizClient } from '@aiquiz/sdk';

const client = new AIQuizClient('your_api_key');

// Get due questions
const questions = await client.getDueQuestions({ topicId: 'uuid' });

// Submit answer
const result = await client.submitAnswer({
  questionId: 'uuid',
  selectedAnswer: 0,
  qualityRating: 4
});
```

## SDK Installation

### Python
```bash
pip install aiquiz-sdk
```

### JavaScript
```bash
npm install @aiquiz/sdk
```

### Flutter
```yaml
dependencies:
  aiquiz_sdk: ^1.0.0
```

## Testing

### Test Environment
- **Base URL**: `https://test-api.aiquiz.com/v1`
- **Test API Key**: Available in developer dashboard
- **Test Data**: Automatically reset daily

### Postman Collection
Download the complete Postman collection from:
`https://api.aiquiz.com/docs/postman-collection.json`

## Support

- **Documentation**: https://docs.aiquiz.com
- **API Status**: https://status.aiquiz.com
- **Support Email**: api-support@aiquiz.com
- **Developer Community**: https://community.aiquiz.com 
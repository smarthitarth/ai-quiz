# AI Quiz - Intelligent Learning Platform

An AI-powered learning application that combines the SuperMemo spaced repetition algorithm with LLM-generated content to create personalized learning experiences.

## 🎯 Overview

AI Quiz is a comprehensive learning platform designed for:
- **Teachers & Educators**: Create and manage quizzes, track student progress
- **Students**: Learn through spaced repetition with AI-generated content
- **Learning Professionals**: Build custom knowledge bases and learning paths
- **Institutions**: Integrate with existing LMS platforms (D2L, Blackboard, etc.)

## 🚀 Key Features

- **SuperMemo Algorithm**: Implements SM-2 spaced repetition for optimal retention
- **AI-Powered Content**: LLM-generated questions and explanations
- **Multi-Platform**: Web, Android, and iOS applications
- **LMS Integration**: Connect with existing learning management systems
- **Custom Knowledge Bases**: Create and manage personalized learning content
- **Progress Analytics**: Detailed learning analytics and insights

## 📁 Project Structure

```
AI Quiz/
├── docs/                    # Documentation
│   ├── technical-design/    # Technical design documents
│   ├── requirements/        # Functional and technical requirements
│   └── api/                # API documentation
├── backend/                 # FastAPI backend
├── frontend/               # Web application
├── mobile/                 # Mobile applications
├── shared/                 # Shared components and utilities
└── deployment/             # Deployment configurations
```

## 🛠️ Quick Start

1. **Backend Setup**:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

3. **Mobile Setup**:
   ```bash
   cd mobile
   flutter pub get
   flutter run
   ```

## 📚 Documentation

- [Technical Design Document](./docs/technical-design/technical-design.md)
- [Requirements Document](./docs/requirements/requirements.md)
- [API Documentation](./docs/api/api-docs.md)
- [Development Phases](./docs/phases/development-phases.md)

## 🤝 Contributing

Please read our [Contributing Guidelines](./CONTRIBUTING.md) before submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details. 
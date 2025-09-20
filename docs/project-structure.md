# Project Structure - AI Quiz Platform

## Overview

This document outlines the complete project structure for the AI Quiz platform, including all directories, files, and their purposes. The structure follows best practices for a modern, scalable application.

## Root Directory Structure

```
AI Quiz/
├── README.md                           # Main project documentation
├── LICENSE                             # MIT License
├── CONTRIBUTING.md                     # Contributing guidelines
├── .gitignore                          # Git ignore rules
├── docker-compose.yml                  # Development environment setup
├── docker-compose.prod.yml             # Production environment setup
├── Makefile                           # Build and deployment commands
├── requirements.txt                    # Python dependencies
├── package.json                       # Node.js dependencies
├── pyproject.toml                     # Python project configuration
├── .env.example                       # Environment variables template
├── .env                               # Local environment variables (gitignored)
├── docs/                              # Documentation directory
├── backend/                           # FastAPI backend application
├── frontend/                          # React web application
├── mobile/                            # Flutter mobile applications
├── shared/                            # Shared utilities and components
├── deployment/                        # Deployment configurations
├── scripts/                           # Utility scripts
└── tests/                             # End-to-end tests
```

## Documentation Structure

```
docs/
├── README.md                          # Documentation overview
├── technical-design/                   # Technical design documents
│   ├── technical-design.md            # Main technical design document
│   ├── architecture-diagrams/         # System architecture diagrams
│   ├── database-schema/               # Database design documents
│   └── api-design/                    # API design specifications
├── requirements/                       # Requirements documents
│   ├── requirements.md                # Main requirements document
│   ├── functional-requirements/       # Detailed functional requirements
│   ├── technical-requirements/        # Technical requirements
│   └── user-stories/                  # User stories and scenarios
├── api/                               # API documentation
│   ├── api-docs.md                   # Complete API documentation
│   ├── postman-collection.json       # Postman collection
│   ├── openapi-spec.yaml             # OpenAPI specification
│   └── examples/                      # API usage examples
├── phases/                            # Development phases
│   ├── development-phases.md          # Main phases document
│   ├── phase-1-foundation/            # Phase 1 deliverables
│   ├── phase-2-learning-engine/       # Phase 2 deliverables
│   ├── phase-3-ui-ux/                # Phase 3 deliverables
│   ├── phase-4-advanced-features/     # Phase 4 deliverables
│   ├── phase-5-testing-security/      # Phase 5 deliverables
│   └── phase-6-launch/                # Phase 6 deliverables
├── deployment/                        # Deployment documentation
│   ├── deployment-guide.md            # Deployment instructions
│   ├── docker-setup.md               # Docker configuration
│   ├── kubernetes/                    # Kubernetes manifests
│   └── monitoring/                    # Monitoring setup
├── user-guides/                       # User documentation
│   ├── teacher-guide.md              # Teacher user guide
│   ├── student-guide.md              # Student user guide
│   ├── admin-guide.md                # Administrator guide
│   └── api-user-guide.md             # API user guide
└── development/                       # Development documentation
    ├── setup-guide.md                # Development setup
    ├── coding-standards.md           # Coding standards
    ├── testing-guide.md              # Testing guidelines
    └── troubleshooting.md            # Common issues and solutions
```

## Backend Structure (FastAPI)

```
backend/
├── README.md                          # Backend documentation
├── requirements.txt                   # Python dependencies
├── requirements-dev.txt               # Development dependencies
├── requirements-test.txt              # Test dependencies
├── pyproject.toml                    # Project configuration
├── Dockerfile                        # Backend container
├── docker-compose.yml                # Backend services
├── .env.example                      # Environment template
├── .env                              # Local environment (gitignored)
├── main.py                           # FastAPI application entry point
├── app/                              # Main application package
│   ├── __init__.py
│   ├── core/                         # Core application components
│   │   ├── __init__.py
│   │   ├── config.py                 # Configuration management
│   │   ├── security.py               # Security utilities
│   │   ├── database.py               # Database connection
│   │   ├── redis.py                  # Redis connection
│   │   └── logging.py                # Logging configuration
│   ├── api/                          # API routes
│   │   ├── __init__.py
│   │   ├── v1/                       # API version 1
│   │   │   ├── __init__.py
│   │   │   ├── auth.py               # Authentication endpoints
│   │   │   ├── knowledge_bases.py    # Knowledge base endpoints
│   │   │   ├── topics.py             # Topic endpoints
│   │   │   ├── questions.py          # Question endpoints
│   │   │   ├── learning.py           # Learning endpoints
│   │   │   ├── ai.py                 # AI integration endpoints
│   │   │   └── analytics.py          # Analytics endpoints
│   │   └── deps.py                   # Dependency injection
│   ├── models/                       # Database models
│   │   ├── __init__.py
│   │   ├── user.py                   # User model
│   │   ├── organization.py           # Organization model
│   │   ├── knowledge_base.py         # Knowledge base model
│   │   ├── topic.py                  # Topic model
│   │   ├── question.py               # Question model
│   │   ├── user_progress.py          # User progress model
│   │   ├── quiz_session.py           # Quiz session model
│   │   └── learning_analytics.py     # Analytics model
│   ├── schemas/                      # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py                   # User schemas
│   │   ├── knowledge_base.py         # Knowledge base schemas
│   │   ├── topic.py                  # Topic schemas
│   │   ├── question.py               # Question schemas
│   │   ├── learning.py               # Learning schemas
│   │   ├── ai.py                     # AI schemas
│   │   └── analytics.py              # Analytics schemas
│   ├── services/                     # Business logic services
│   │   ├── __init__.py
│   │   ├── auth_service.py           # Authentication service
│   │   ├── user_service.py           # User management service
│   │   ├── knowledge_base_service.py # Knowledge base service
│   │   ├── topic_service.py          # Topic service
│   │   ├── question_service.py       # Question service
│   │   ├── learning_service.py       # Learning engine service
│   │   ├── supermemo_service.py      # SuperMemo algorithm service
│   │   ├── ai_service.py             # AI integration service
│   │   ├── analytics_service.py      # Analytics service
│   │   └── lms_service.py            # LMS integration service
│   ├── algorithms/                   # Learning algorithms
│   │   ├── __init__.py
│   │   ├── supermemo.py              # SuperMemo SM-2 implementation
│   │   ├── adaptive_learning.py      # Adaptive learning algorithms
│   │   └── question_selection.py     # Question selection algorithms
│   ├── integrations/                 # External integrations
│   │   ├── __init__.py
│   │   ├── openai_client.py          # OpenAI integration
│   │   ├── claude_client.py          # Claude integration
│   │   ├── lti_client.py             # LTI integration
│   │   └── email_client.py           # Email service integration
│   ├── utils/                        # Utility functions
│   │   ├── __init__.py
│   │   ├── validators.py             # Data validation utilities
│   │   ├── formatters.py             # Data formatting utilities
│   │   ├── pagination.py             # Pagination utilities
│   │   └── cache.py                  # Caching utilities
│   └── tests/                        # Backend tests
│       ├── __init__.py
│       ├── conftest.py               # Test configuration
│       ├── test_api/                 # API tests
│       ├── test_services/            # Service tests
│       ├── test_algorithms/          # Algorithm tests
│       └── test_integrations/        # Integration tests
├── alembic/                          # Database migrations
│   ├── versions/                     # Migration files
│   ├── env.py                        # Alembic environment
│   └── alembic.ini                   # Alembic configuration
├── scripts/                          # Utility scripts
│   ├── setup_db.py                   # Database setup script
│   ├── seed_data.py                  # Seed data script
│   ├── backup_db.py                  # Database backup script
│   └── health_check.py               # Health check script
└── logs/                             # Application logs
    ├── app.log                       # Application logs
    ├── error.log                     # Error logs
    └── access.log                    # Access logs
```

## Frontend Structure (React + TypeScript)

```
frontend/
├── README.md                          # Frontend documentation
├── package.json                       # Node.js dependencies
├── package-lock.json                  # Locked dependencies
├── tsconfig.json                      # TypeScript configuration
├── vite.config.ts                     # Vite build configuration
├── tailwind.config.js                 # Tailwind CSS configuration
├── postcss.config.js                  # PostCSS configuration
├── .env.example                       # Environment template
├── .env                               # Local environment (gitignored)
├── Dockerfile                         # Frontend container
├── public/                            # Static assets
│   ├── index.html                     # HTML template
│   ├── favicon.ico                    # Favicon
│   ├── manifest.json                  # PWA manifest
│   └── assets/                        # Static assets
├── src/                               # Source code
│   ├── main.tsx                       # Application entry point
│   ├── App.tsx                        # Root component
│   ├── index.css                      # Global styles
│   ├── types/                         # TypeScript type definitions
│   │   ├── index.ts                   # Type exports
│   │   ├── user.ts                    # User types
│   │   ├── knowledge-base.ts          # Knowledge base types
│   │   ├── topic.ts                   # Topic types
│   │   ├── question.ts                # Question types
│   │   ├── learning.ts                # Learning types
│   │   └── analytics.ts               # Analytics types
│   ├── components/                    # Reusable components
│   │   ├── common/                    # Common components
│   │   │   ├── Button.tsx             # Button component
│   │   │   ├── Input.tsx              # Input component
│   │   │   ├── Modal.tsx              # Modal component
│   │   │   ├── Loading.tsx            # Loading component
│   │   │   └── ErrorBoundary.tsx      # Error boundary
│   │   ├── layout/                    # Layout components
│   │   │   ├── Header.tsx             # Header component
│   │   │   ├── Sidebar.tsx            # Sidebar component
│   │   │   ├── Footer.tsx             # Footer component
│   │   │   └── Layout.tsx             # Main layout
│   │   ├── auth/                      # Authentication components
│   │   │   ├── LoginForm.tsx          # Login form
│   │   │   ├── RegisterForm.tsx       # Registration form
│   │   │   └── ForgotPassword.tsx     # Password reset
│   │   ├── dashboard/                 # Dashboard components
│   │   │   ├── StudentDashboard.tsx   # Student dashboard
│   │   │   ├── TeacherDashboard.tsx   # Teacher dashboard
│   │   │   └── AdminDashboard.tsx     # Admin dashboard
│   │   ├── learning/                  # Learning components
│   │   │   ├── QuizInterface.tsx      # Quiz interface
│   │   │   ├── QuestionCard.tsx       # Question display
│   │   │   ├── ProgressTracker.tsx    # Progress tracking
│   │   │   └── ResultsSummary.tsx     # Results display
│   │   ├── content/                   # Content management
│   │   │   ├── KnowledgeBaseForm.tsx  # Knowledge base form
│   │   │   ├── TopicForm.tsx          # Topic form
│   │   │   ├── QuestionForm.tsx       # Question form
│   │   │   └── ContentEditor.tsx      # Content editor
│   │   └── analytics/                 # Analytics components
│   │       ├── ProgressChart.tsx      # Progress charts
│   │       ├── AnalyticsDashboard.tsx # Analytics dashboard
│   │       └── ReportGenerator.tsx    # Report generation
│   ├── pages/                         # Page components
│   │   ├── Home.tsx                   # Home page
│   │   ├── Login.tsx                  # Login page
│   │   ├── Register.tsx               # Registration page
│   │   ├── Dashboard.tsx              # Dashboard page
│   │   ├── Learning.tsx               # Learning page
│   │   ├── KnowledgeBases.tsx         # Knowledge bases page
│   │   ├── Topics.tsx                 # Topics page
│   │   ├── Questions.tsx              # Questions page
│   │   ├── Analytics.tsx              # Analytics page
│   │   └── Settings.tsx               # Settings page
│   ├── hooks/                         # Custom React hooks
│   │   ├── useAuth.ts                 # Authentication hook
│   │   ├── useApi.ts                  # API hook
│   │   ├── useLearning.ts             # Learning hook
│   │   ├── useAnalytics.ts            # Analytics hook
│   │   └── useWebSocket.ts            # WebSocket hook
│   ├── services/                      # API services
│   │   ├── api.ts                     # Base API client
│   │   ├── auth.ts                    # Authentication service
│   │   ├── knowledgeBases.ts          # Knowledge base service
│   │   ├── topics.ts                  # Topic service
│   │   ├── questions.ts               # Question service
│   │   ├── learning.ts                # Learning service
│   │   ├── ai.ts                      # AI service
│   │   └── analytics.ts               # Analytics service
│   ├── store/                         # State management
│   │   ├── index.ts                   # Store configuration
│   │   ├── authSlice.ts               # Authentication slice
│   │   ├── learningSlice.ts           # Learning slice
│   │   ├── contentSlice.ts            # Content slice
│   │   └── analyticsSlice.ts          # Analytics slice
│   ├── utils/                         # Utility functions
│   │   ├── constants.ts               # Application constants
│   │   ├── helpers.ts                 # Helper functions
│   │   ├── validators.ts              # Validation functions
│   │   └── formatters.ts              # Formatting functions
│   └── styles/                        # Style files
│       ├── components.css             # Component styles
│       ├── pages.css                  # Page styles
│       └── themes.css                 # Theme styles
├── tests/                             # Frontend tests
│   ├── setup.ts                       # Test setup
│   ├── components/                    # Component tests
│   ├── pages/                         # Page tests
│   ├── hooks/                         # Hook tests
│   └── utils/                         # Utility tests
└── dist/                              # Build output (gitignored)
```

## Mobile Structure (Flutter)

```
mobile/
├── README.md                          # Mobile documentation
├── pubspec.yaml                       # Flutter dependencies
├── pubspec.lock                       # Locked dependencies
├── analysis_options.yaml              # Dart analysis options
├── android/                           # Android-specific files
│   ├── app/                           # Android app
│   │   ├── src/                       # Source files
│   │   ├── build.gradle               # Build configuration
│   │   └── proguard-rules.pro        # ProGuard rules
│   ├── gradle/                        # Gradle wrapper
│   ├── build.gradle                   # Project build file
│   └── gradle.properties              # Gradle properties
├── ios/                               # iOS-specific files
│   ├── Runner/                        # iOS app
│   │   ├── AppDelegate.swift          # App delegate
│   │   ├── Info.plist                 # App info
│   │   └── LaunchScreen.storyboard    # Launch screen
│   └── Runner.xcodeproj/              # Xcode project
├── lib/                               # Dart source code
│   ├── main.dart                      # Application entry point
│   ├── app.dart                       # App widget
│   ├── core/                          # Core functionality
│   │   ├── constants/                 # App constants
│   │   │   ├── app_constants.dart     # App constants
│   │   │   ├── api_constants.dart     # API constants
│   │   │   └── theme_constants.dart   # Theme constants
│   │   ├── services/                  # Core services
│   │   │   ├── api_service.dart       # API service
│   │   │   ├── auth_service.dart      # Authentication service
│   │   │   ├── storage_service.dart   # Local storage
│   │   │   ├── notification_service.dart # Push notifications
│   │   │   └── connectivity_service.dart # Network connectivity
│   │   ├── utils/                     # Utility functions
│   │   │   ├── validators.dart        # Validation utilities
│   │   │   ├── formatters.dart        # Formatting utilities
│   │   │   └── helpers.dart           # Helper functions
│   │   └── models/                    # Data models
│   │       ├── user.dart              # User model
│   │       ├── knowledge_base.dart    # Knowledge base model
│   │       ├── topic.dart             # Topic model
│   │       ├── question.dart          # Question model
│   │       └── progress.dart          # Progress model
│   ├── features/                      # Feature modules
│   │   ├── auth/                      # Authentication feature
│   │   │   ├── screens/               # Auth screens
│   │   │   │   ├── login_screen.dart  # Login screen
│   │   │   │   ├── register_screen.dart # Registration screen
│   │   │   │   └── forgot_password_screen.dart # Password reset
│   │   │   ├── widgets/               # Auth widgets
│   │   │   │   ├── login_form.dart    # Login form
│   │   │   │   └── register_form.dart # Registration form
│   │   │   └── controllers/           # Auth controllers
│   │   │       └── auth_controller.dart # Auth state management
│   │   ├── dashboard/                 # Dashboard feature
│   │   │   ├── screens/               # Dashboard screens
│   │   │   │   ├── student_dashboard.dart # Student dashboard
│   │   │   │   ├── teacher_dashboard.dart # Teacher dashboard
│   │   │   │   └── admin_dashboard.dart # Admin dashboard
│   │   │   ├── widgets/               # Dashboard widgets
│   │   │   │   ├── progress_card.dart # Progress card
│   │   │   │   ├── stats_card.dart    # Stats card
│   │   │   │   └── quick_actions.dart # Quick actions
│   │   │   └── controllers/           # Dashboard controllers
│   │   │       └── dashboard_controller.dart # Dashboard state
│   │   ├── learning/                  # Learning feature
│   │   │   ├── screens/               # Learning screens
│   │   │   │   ├── quiz_screen.dart   # Quiz screen
│   │   │   │   ├── question_screen.dart # Question screen
│   │   │   │   └── results_screen.dart # Results screen
│   │   │   ├── widgets/               # Learning widgets
│   │   │   │   ├── question_card.dart # Question card
│   │   │   │   ├── answer_options.dart # Answer options
│   │   │   │   └── progress_indicator.dart # Progress indicator
│   │   │   └── controllers/           # Learning controllers
│   │   │       └── learning_controller.dart # Learning state
│   │   ├── content/                   # Content feature
│   │   │   ├── screens/               # Content screens
│   │   │   │   ├── knowledge_bases_screen.dart # Knowledge bases
│   │   │   │   ├── topics_screen.dart # Topics screen
│   │   │   │   └── questions_screen.dart # Questions screen
│   │   │   ├── widgets/               # Content widgets
│   │   │   │   ├── knowledge_base_card.dart # Knowledge base card
│   │   │   │   ├── topic_card.dart    # Topic card
│   │   │   │   └── question_card.dart # Question card
│   │   │   └── controllers/           # Content controllers
│   │   │       └── content_controller.dart # Content state
│   │   └── analytics/                 # Analytics feature
│   │       ├── screens/               # Analytics screens
│   │       │   ├── analytics_screen.dart # Analytics screen
│   │       │   └── reports_screen.dart # Reports screen
│   │       ├── widgets/               # Analytics widgets
│   │       │   ├── progress_chart.dart # Progress chart
│   │       │   └── stats_widget.dart  # Stats widget
│   │       └── controllers/           # Analytics controllers
│   │           └── analytics_controller.dart # Analytics state
│   ├── shared/                        # Shared components
│   │   ├── widgets/                   # Shared widgets
│   │   │   ├── custom_button.dart     # Custom button
│   │   │   ├── custom_text_field.dart # Custom text field
│   │   │   ├── loading_indicator.dart # Loading indicator
│   │   │   └── error_widget.dart      # Error widget
│   │   ├── themes/                    # App themes
│   │   │   ├── app_theme.dart         # App theme
│   │   │   ├── light_theme.dart       # Light theme
│   │   │   └── dark_theme.dart        # Dark theme
│   │   └── routes/                    # App routes
│   │       ├── app_router.dart        # App router
│   │       └── route_names.dart       # Route names
│   └── test/                          # Tests
│       ├── widget_test.dart           # Widget tests
│       ├── integration_test.dart      # Integration tests
│       └── mocks/                     # Test mocks
└── assets/                            # App assets
    ├── images/                        # Images
    ├── icons/                         # Icons
    └── fonts/                         # Custom fonts
```

## Shared Structure

```
shared/
├── README.md                          # Shared components documentation
├── types/                             # Shared TypeScript types
│   ├── index.ts                       # Type exports
│   ├── api.ts                         # API types
│   ├── models.ts                      # Data model types
│   └── enums.ts                       # Enum definitions
├── utils/                             # Shared utilities
│   ├── index.ts                       # Utility exports
│   ├── validation.ts                  # Validation utilities
│   ├── formatting.ts                  # Formatting utilities
│   ├── constants.ts                   # Shared constants
│   └── helpers.ts                     # Helper functions
├── components/                        # Shared React components
│   ├── index.ts                       # Component exports
│   ├── common/                        # Common components
│   ├── forms/                         # Form components
│   └── charts/                        # Chart components
└── styles/                            # Shared styles
    ├── index.css                      # Shared CSS
    ├── variables.css                  # CSS variables
    └── components.css                 # Component styles
```

## Deployment Structure

```
deployment/
├── README.md                          # Deployment documentation
├── docker/                            # Docker configurations
│   ├── backend/                       # Backend Docker files
│   │   ├── Dockerfile                 # Backend Dockerfile
│   │   └── docker-compose.yml         # Backend services
│   ├── frontend/                      # Frontend Docker files
│   │   ├── Dockerfile                 # Frontend Dockerfile
│   │   └── nginx.conf                 # Nginx configuration
│   └── mobile/                        # Mobile build files
│       └── build-scripts/             # Build scripts
├── kubernetes/                        # Kubernetes manifests
│   ├── namespaces/                    # Namespace definitions
│   ├── deployments/                   # Deployment manifests
│   ├── services/                      # Service manifests
│   ├── configmaps/                    # ConfigMap manifests
│   ├── secrets/                       # Secret manifests
│   ├── ingress/                       # Ingress manifests
│   └── monitoring/                    # Monitoring manifests
├── terraform/                         # Infrastructure as Code
│   ├── main.tf                        # Main Terraform configuration
│   ├── variables.tf                   # Terraform variables
│   ├── outputs.tf                     # Terraform outputs
│   ├── modules/                       # Terraform modules
│   │   ├── database/                  # Database module
│   │   ├── compute/                   # Compute module
│   │   ├── networking/                # Networking module
│   │   └── monitoring/                # Monitoring module
│   └── environments/                  # Environment-specific configs
│       ├── development/               # Development environment
│       ├── staging/                   # Staging environment
│       └── production/                # Production environment
├── scripts/                           # Deployment scripts
│   ├── deploy.sh                      # Main deployment script
│   ├── backup.sh                      # Backup script
│   ├── restore.sh                     # Restore script
│   ├── health-check.sh                # Health check script
│   └── monitoring/                    # Monitoring scripts
│       ├── setup-prometheus.sh        # Prometheus setup
│       ├── setup-grafana.sh           # Grafana setup
│       └── setup-alerting.sh          # Alerting setup
└── configs/                           # Configuration files
    ├── nginx/                         # Nginx configurations
    ├── redis/                         # Redis configurations
    ├── postgresql/                    # PostgreSQL configurations
    └── monitoring/                    # Monitoring configurations
```

## Scripts Structure

```
scripts/
├── README.md                          # Scripts documentation
├── setup/                             # Setup scripts
│   ├── setup-dev.sh                   # Development setup
│   ├── setup-prod.sh                  # Production setup
│   ├── setup-database.sh              # Database setup
│   └── setup-monitoring.sh            # Monitoring setup
├── build/                             # Build scripts
│   ├── build-backend.sh               # Backend build
│   ├── build-frontend.sh              # Frontend build
│   ├── build-mobile.sh                # Mobile build
│   └── build-all.sh                   # Build all components
├── deploy/                            # Deployment scripts
│   ├── deploy-backend.sh              # Backend deployment
│   ├── deploy-frontend.sh             # Frontend deployment
│   ├── deploy-mobile.sh               # Mobile deployment
│   └── deploy-all.sh                  # Deploy all components
├── test/                              # Testing scripts
│   ├── run-tests.sh                   # Run all tests
│   ├── test-backend.sh                # Backend tests
│   ├── test-frontend.sh               # Frontend tests
│   └── test-mobile.sh                 # Mobile tests
├── maintenance/                       # Maintenance scripts
│   ├── backup-database.sh             # Database backup
│   ├── restore-database.sh            # Database restore
│   ├── cleanup-logs.sh                # Log cleanup
│   └── health-check.sh                # Health check
└── utils/                             # Utility scripts
    ├── generate-docs.sh               # Documentation generation
    ├── update-dependencies.sh         # Dependency updates
    ├── code-quality.sh                # Code quality checks
    └── security-scan.sh               # Security scanning
```

## Tests Structure

```
tests/
├── README.md                          # Testing documentation
├── e2e/                               # End-to-end tests
│   ├── cypress/                       # Cypress tests
│   │   ├── e2e/                       # E2E test specs
│   │   ├── fixtures/                  # Test fixtures
│   │   ├── support/                   # Cypress support
│   │   └── cypress.config.js          # Cypress configuration
│   ├── playwright/                    # Playwright tests
│   │   ├── tests/                     # Test specs
│   │   ├── fixtures/                  # Test fixtures
│   │   └── playwright.config.js       # Playwright configuration
│   └── selenium/                      # Selenium tests
│       ├── tests/                     # Test specs
│       ├── drivers/                   # Web drivers
│       └── config/                    # Selenium configuration
├── performance/                       # Performance tests
│   ├── k6/                            # K6 performance tests
│   │   ├── scripts/                   # K6 test scripts
│   │   └── config/                    # K6 configuration
│   ├── artillery/                     # Artillery tests
│   │   ├── scenarios/                 # Test scenarios
│   │   └── config/                    # Artillery configuration
│   └── jmeter/                        # JMeter tests
│       ├── test-plans/                # Test plans
│       └── config/                    # JMeter configuration
├── security/                          # Security tests
│   ├── owasp-zap/                     # OWASP ZAP tests
│   ├── sonarqube/                     # SonarQube analysis
│   └── dependency-check/              # Dependency vulnerability checks
└── load/                              # Load testing
    ├── scenarios/                     # Load test scenarios
    ├── data/                          # Test data
    └── reports/                       # Test reports
```

## Environment Configuration

### Development Environment
```bash
# .env.development
NODE_ENV=development
API_URL=http://localhost:8000
DATABASE_URL=postgresql://user:password@localhost:5432/aiquiz_dev
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=your_openai_key
CLAUDE_API_KEY=your_claude_key
```

### Staging Environment
```bash
# .env.staging
NODE_ENV=staging
API_URL=https://staging-api.aiquiz.com
DATABASE_URL=postgresql://user:password@staging-db:5432/aiquiz_staging
REDIS_URL=redis://staging-redis:6379
OPENAI_API_KEY=your_openai_key
CLAUDE_API_KEY=your_claude_key
```

### Production Environment
```bash
# .env.production
NODE_ENV=production
API_URL=https://api.aiquiz.com
DATABASE_URL=postgresql://user:password@prod-db:5432/aiquiz_prod
REDIS_URL=redis://prod-redis:6379
OPENAI_API_KEY=your_openai_key
CLAUDE_API_KEY=your_claude_key
```

## Git Configuration

### .gitignore
```gitignore
# Dependencies
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.venv/

# Build outputs
dist/
build/
*.egg-info/

# Environment files
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# Logs
*.log
logs/

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db

# Test coverage
coverage/
.nyc_output/

# Mobile build files
android/app/build/
ios/build/
*.apk
*.ipa

# Docker
.dockerignore

# Terraform
*.tfstate
*.tfstate.backup
.terraform/

# Temporary files
*.tmp
*.temp
```

## Conclusion

This comprehensive project structure provides a solid foundation for building the AI Quiz platform. The structure follows modern development practices and is designed to scale with the application's growth. Each component has its own dedicated space with clear separation of concerns, making the codebase maintainable and easy to navigate. 
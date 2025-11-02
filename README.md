# 🖨️ PrintSmart - Complete Print Management System

A comprehensive print job management system built with FastAPI, featuring user authentication, file upload/storage, job queuing, and a testing interface.

## 📋 Features

### ✅ **Completed Phases**
- **Phase 1**: Environment setup with Docker, PostgreSQL, Redis, RabbitMQ
- **Phase 2**: JWT-based authentication (register/login/logout/refresh)
- **Phase 3**: File management with S3-compatible storage
- **Phase 4**: Print job management with priority queuing

### 🔧 **Technical Stack**
- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Database**: PostgreSQL with Alembic migrations
- **Cache**: Redis for session management
- **Queue**: RabbitMQ for async job processing
- **Storage**: AWS S3 or MinIO for file storage
- **Frontend**: Vanilla HTML/CSS/JS testing interface
- **Containerization**: Docker & Docker Compose

## 🚀 **Quick Start (New Device)**

### **Prerequisites**
- Docker & Docker Compose
- Git
- Python 3.9+ (optional, for local development)

### **1. Clone the Repository**
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd printPro
```

### **2. Environment Setup**
```bash
# Copy environment template
cd backend
cp .env.example .env

# Edit .env with your configuration
# IMPORTANT: Update database passwords, JWT secret, and AWS credentials
notepad .env  # or your preferred editor
```

### **3. Start All Services**
```bash
# From project root
docker-compose up --build
```

### **4. Run Database Migrations**
```bash
# In a new terminal
docker-compose exec backend alembic upgrade head
```

### **5. Start Frontend (Optional)**
```bash
# In a new terminal
python serve_frontend.py
# Or manually: cd frontend && python -m http.server 3000
```

### **6. Access the Application**
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Frontend Testing**: http://localhost:3000

## 🛠️ **Development Setup (Without Docker)**

If you prefer local development without Docker:

```bash
# Install Python dependencies
cd backend
python -m venv .venv
.\.venv\Scripts\Activate  # Windows
pip install -r requirements.txt

# Start local services (PostgreSQL, Redis, RabbitMQ)
# Then run the app
uvicorn app.main:app --reload
```

## 📁 **Project Structure**

```
printPro/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # API routes (auth, files, jobs)
│   │   ├── models.py       # SQLAlchemy models
│   │   ├── schemas.py      # Pydantic schemas
│   │   ├── services/       # Business logic (storage, jobs)
│   │   ├── utils/          # JWT, security utilities
│   │   └── main.py         # FastAPI app entrypoint
│   ├── tests/              # Unit tests
│   ├── alembic/            # Database migrations
│   ├── .env.example        # Environment template
│   └── requirements.txt    # Python dependencies
├── frontend/               # Testing interface
│   ├── index.html         # Main interface
│   ├── styles.css         # Styling
│   └── app.js             # JavaScript logic
├── docker-compose.yml     # Multi-service setup
└── docs/                  # Documentation
```

## 🔐 **Environment Configuration**

Key environment variables to configure:

```bash
# Database
DATABASE_URL=postgresql://user:pass@postgres/printsmart

# Redis & RabbitMQ
REDIS_URL=redis://redis:6379/0
RABBITMQ_URL=amqp://user:pass@rabbitmq:5672//

# Security
JWT_SECRET=your-super-secret-jwt-key-here

# AWS S3 (or MinIO)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
S3_BUCKET=your-bucket-name
S3_ENDPOINT=  # Leave empty for AWS, or http://minio:9000 for MinIO
```

## 🧪 **Testing the API**

Use the built-in frontend interface or test manually:

```bash
# Register a user
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

## 📚 **API Endpoints**

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/refresh` - Refresh access token
- `POST /auth/logout` - Logout user

### File Management
- `POST /files/upload` - Upload file
- `GET /files/` - List user files
- `DELETE /files/{id}` - Delete file

### Job Management
- `POST /jobs/` - Create print job
- `GET /jobs/` - List user jobs
- `GET /jobs/{id}` - Get job details
- `DELETE /jobs/{id}` - Cancel job
- `GET /jobs/queue/status` - Queue statistics

## 🔄 **Development Workflow**

1. **Pull latest changes**: `git pull origin master`
2. **Create feature branch**: `git checkout -b feature/new-feature`
3. **Make changes and test**
4. **Commit changes**: `git commit -m "Add new feature"`
5. **Push branch**: `git push origin feature/new-feature`
6. **Create Pull Request** on GitHub

## 🚀 **Deployment**

### **Production Deployment**
```bash
# Build and deploy
docker-compose -f docker-compose.prod.yml up --build -d

# Run migrations
docker-compose -f docker-compose.prod.yml exec backend alembic upgrade head
```

### **Environment Variables for Production**
- Use strong, unique passwords
- Set `JWT_SECRET` to a cryptographically secure random string
- Configure proper AWS S3 credentials
- Use managed database services (RDS, etc.)

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Ensure all tests pass
6. Submit a pull request

## 📝 **License**

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 **Support**

For questions or issues:
- Check the [API Documentation](http://localhost:8000/docs)
- Review the [Development Guide](./docs/backend-development.md)
- Open an issue on GitHub

---

**Built with ❤️ using FastAPI, SQLAlchemy, and Docker**
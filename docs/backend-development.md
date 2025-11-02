# PrintSmart — Backend Development Documentation

## 1. Overview

The backend of **PrintSmart** serves as the central intelligence for the entire printing automation ecosystem. It handles user authentication, document management, print job orchestration, payment processing, printer communication, and administrative control. The backend is designed for scalability, modularity, and security.

---

## 2. Technology Stack

| Component       | Technology                          | Purpose                                   |
| --------------- | ----------------------------------- | ----------------------------------------- |
| Framework       | **FastAPI / Django REST Framework** | RESTful API development                   |
| Database        | **PostgreSQL**                      | Data storage and relationships            |
| Queue           | **RabbitMQ / Celery**               | Asynchronous job processing               |
| Cache           | **Redis**                           | Session, caching, and job synchronization |
| Storage         | **Amazon S3 / MinIO**               | File storage for uploaded documents       |
| Payment Gateway | **Razorpay**                        | Token purchase and payment reconciliation |
| Monitoring      | **Prometheus + Grafana**            | Metrics and performance tracking          |
| Logging         | **ELK / Opensearch Stack**          | Log aggregation and querying              |

---

## 3. Development Phases

The backend development is divided into **seven main phases**, from initial setup to deployment and scaling.

---

### 🧱 Phase 1: Environment Setup

**Goal:** Prepare the development environment and base configurations.

**Tasks:**

1. Initialize a Git repository.
2. Set up a Python virtual environment.
3. Install dependencies:

   * `fastapi`, `uvicorn`, `sqlalchemy`, `psycopg2-binary`, `pydantic`, `python-jose`, `redis`, `celery`, `boto3`, `requests`, `razorpay`.
4. Configure `.env` for secrets:

   ```env
   DATABASE_URL=postgresql://user:pass@localhost/printsmart
   REDIS_URL=redis://localhost:6379
   RABBITMQ_URL=amqp://localhost
   AWS_ACCESS_KEY=...
   AWS_SECRET_KEY=...
   RAZORPAY_KEY=...
   JWT_SECRET=...
   ```
5. Initialize **Docker** containers for PostgreSQL, Redis, and RabbitMQ.
6. Configure project directory:

   ```bash
   backend/
   ├── app/
   │   ├── api/
   │   ├── models/
   │   ├── services/
   │   ├── workers/
   │   ├── utils/
   │   └── main.py
   ├── tests/
   ├── requirements.txt
   └── Dockerfile
   ```

---

### 🔐 Phase 2: Authentication & User Management

**Goal:** Build a secure authentication system.

**Tasks:**

* Create user model with fields: `email`, `password_hash`, `role`, `created_at`.
* Implement JWT-based authentication:

  * `/auth/register`
  * `/auth/login`
  * `/auth/refresh`
  * `/auth/logout`
* Hash passwords using **bcrypt**.
* Role-based access control for **admin**, **user**, and **printer_owner**.

**Deliverables:**

* User registration and login flow.
* Token issuance and validation.
* Access-controlled API endpoints.

---

### 📄 Phase 3: File Management Module

**Goal:** Enable upload, preview, and conversion of files.

**Tasks:**

* Create `files` table for metadata (filename, user_id, size, path, etc.).
* Implement file upload endpoint `/files/upload`.
* Use S3/MinIO for storage (via presigned URLs).
* Implement PDF conversion service (DOCX → PDF, Image → PDF).
* Add file deletion and preview endpoints.

**Deliverables:**

* Secure file upload with validation.
* File metadata management in DB.
* S3/MinIO integration.

---

### 🖨️ Phase 4: Print Job Management

**Goal:** Implement full lifecycle for print jobs.

**Tasks:**

* Design `print_jobs` table with `status`, `cost_tokens`, `printer_id`, and timestamps.
* Create APIs:

  * `POST /print_jobs` → create new job
  * `GET /print_jobs/:id` → get status
  * `POST /print_jobs/:id/cancel` → cancel job
* Integrate with **Celery** workers for asynchronous job handling.
* Add logic to calculate cost and hold tokens from user account.

**Deliverables:**

* End-to-end job creation and status management.
* Async job handling with retries and error management.

---

### 💰 Phase 5: Payment and Token Management

**Goal:** Implement the token-based payment flow using Razorpay.

**Tasks:**

* Create `user_tokens` and `payments` tables.
* API endpoints:

  * `/payments/create_order` — creates Razorpay order.
  * `/payments/webhook` — handles Razorpay callbacks.
* Implement signature verification for webhook.
* Update token balances and maintain transaction logs.
* Allow partial refunds for failed or cancelled print jobs.

**Deliverables:**

* Token-based wallet system.
* Razorpay order creation and reconciliation.
* Secure webhook validation.

---

### 🖥️ Phase 6: Printer Agent & Communication

**Goal:** Develop APIs and protocols for printer management and real-time communication.

**Tasks:**

* Create `printers` table (id, ip, mac, owner, status, last_seen).
* Implement `/printers` endpoints for registration and status checks.
* Build WebSocket gateway for printer communication.
* Printer Agent connects using JWT/mTLS.
* Backend sends print jobs and receives status updates.
* Maintain printer heartbeats every 15 seconds.

**Deliverables:**

* Printer registration and monitoring API.
* WebSocket integration for live updates.
* Real-time printer health dashboard.

---

### 🧩 Phase 7: Admin, Monitoring & Deployment

**Goal:** Provide administrative control, analytics, and deploy the backend.

**Tasks:**

* Build admin APIs:

  * `/admin/stats` — usage, jobs, payments summary.
  * `/admin/printers/:id/force_offline` — manual override.
* Add audit logging for all sensitive actions.
* Integrate **Prometheus** metrics exporter.
* Add **Grafana** dashboard for queue health, worker metrics, and job latency.
* Containerize backend with Docker and deploy to **Kubernetes** or **AWS ECS**.
* Set up CI/CD using GitHub Actions or Jenkins.

**Deliverables:**

* Admin APIs and dashboards.
* Complete monitoring and alerting stack.
* Production-ready deployment pipeline.

---

## 4. Security Considerations

* **Authentication:** JWT-based access control.
* **Encryption:** TLS for all communications.
* **File Access:** S3 presigned URLs with expiry.
* **Data Integrity:** Database transactions for critical updates.
* **Payment Security:** Razorpay webhook signature verification.
* **Rate Limiting:** Protect against brute force attacks.
* **Input Sanitization:** Validate all user inputs and file types.

---

## 5. Testing and QA

* **Unit Tests:** For authentication, file handling, and token logic.
* **Integration Tests:** For end-to-end job creation to printing.
* **Load Tests:** Simulate concurrent users and print jobs.
* **Security Tests:** Verify JWT expiry, file URL expiry, and payment validation.

Tools: `pytest`, `locust`, `postman`, `bandit` (for security scanning).

---

## 6. Deployment Checklist

1. ✅ Docker build for backend.
2. ✅ Environment variables managed via `.env` or secrets manager.
3. ✅ CI/CD pipeline configured (GitHub Actions / Jenkins).
4. ✅ Database migrations (Alembic/Django ORM).
5. ✅ Monitoring agents enabled.
6. ✅ API load testing and failover verification.

---

## 7. Future Enhancements

* Multi-region printer clusters.
* Print analytics and usage forecasting.
* ML-based cost optimization engine.
* OCR-based auto-document detection.
* Integration with Google Drive/OneDrive.

---

**End of Backend Development Documentation.**

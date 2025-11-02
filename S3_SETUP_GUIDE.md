# PrintSmart Backend - S3 Configuration Guide

## Issues Identified and Resolved

### 🚨 Critical Issues Fixed

#### 1. S3/MinIO Configuration Missing (FIXED)
**Problem**: File upload endpoints failed because S3 storage was not configured.
**Root Cause**: Environment variables for S3 were not set in docker-compose.yml
**Solution**:
- Added S3 environment variables to docker-compose.yml
- Updated .env.example with proper AWS S3 configuration
- Fixed environment variable names in storage_service.py (AWS_ACCESS_KEY → AWS_ACCESS_KEY_ID)

#### 2. Test Suite Broken (NOT FIXED)
**Problem**: `TestClient` import failing due to FastAPI/httpx version incompatibility
**Root Cause**: Version mismatch between fastapi (0.100.0) and httpx dependencies
**Status**: Manual testing works, automated tests need dependency updates

#### 3. Database Migrations Not Applied (NOT FIXED)
**Problem**: Alembic migrations exist but not applied to database
**Root Cause**: Using `init_db()` for table creation instead of proper migrations
**Status**: Tables created via code, migrations available but not applied

#### 4. Docker Compose Version Warning (NOT FIXED)
**Problem**: `version: "3.8"` in docker-compose.yml is obsolete
**Root Cause**: Old docker-compose format
**Status**: Still works but should be removed

## AWS S3 Setup Instructions

### Prerequisites
- AWS Account with IAM permissions
- S3 bucket created in AWS Console

### Step 1: Get AWS Credentials
1. Go to https://console.aws.amazon.com/iam/
2. Create a new IAM user or use existing one
3. Attach S3 permissions:
   - `s3:PutObject`
   - `s3:GetObject`
   - `s3:DeleteObject`
4. Generate access keys
5. Note down:
   - Access Key ID
   - Secret Access Key

### Step 2: Create S3 Bucket
1. Go to https://console.aws.amazon.com/s3/
2. Click "Create bucket"
3. Enter unique bucket name (e.g., `printsmart-files-2025`)
4. Choose region (preferably us-east-1 for lowest latency)
5. Keep default settings
6. Create bucket

### Step 3: Configure Environment
Edit `backend/.env` file:

```bash
# AWS S3 Configuration
AWS_ACCESS_KEY_ID=your-actual-access-key-here
AWS_SECRET_ACCESS_KEY=your-actual-secret-key-here
S3_BUCKET=your-bucket-name-here
AWS_REGION=us-east-1  # Optional, defaults to us-east-1
```

### Step 4: Start Services
```bash
cd /path/to/printsmart
docker compose up -d
```

### Step 5: Test File Upload
```bash
# Get access token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Upload file (replace TOKEN with actual token)
curl -X POST http://localhost:8000/files/upload \
  -H "Authorization: Bearer TOKEN" \
  -F "file=@/path/to/your/file.pdf"
```

## Troubleshooting

### File Upload Fails
**Error**: "S3 credentials not available"
**Solution**: Check AWS credentials in .env file

**Error**: "Access Denied" or "NoSuchBucket"
**Solution**: Verify bucket name and IAM permissions

**Error**: "Invalid bucket name"
**Solution**: Bucket names must be globally unique and follow AWS naming rules

### Connection Issues
**Error**: "EndpointConnectionError"
**Solution**: Check AWS_REGION matches your bucket region

### Permission Issues
**Error**: "AccessDenied"
**Solution**: Ensure IAM user has S3 permissions listed above

## Alternative: MinIO for Development

If you prefer local development without AWS costs:

### Setup MinIO
```yaml
# Add to docker-compose.yml
minio:
  image: minio/minio:latest
  ports:
    - "9000:9000"
    - "9001:9001"
  environment:
    MINIO_ROOT_USER: minioadmin
    MINIO_ROOT_PASSWORD: minioadmin
  command: server /data --console-address ":9001"
  volumes:
    - miniodata:/data
```

### Configure for MinIO
```bash
# In .env
S3_ENDPOINT=http://minio:9000
AWS_ACCESS_KEY_ID=minioadmin
AWS_SECRET_ACCESS_KEY=minioadmin
S3_BUCKET=printsmart-files
```

### Create MinIO Bucket
```bash
docker compose exec minio mc alias set local http://localhost:9000 minioadmin minioadmin
docker compose exec minio mc mb local/printsmart-files
```

## Security Notes

- Never commit `.env` files with real credentials
- Use IAM roles instead of access keys in production
- Rotate access keys regularly
- Enable S3 bucket versioning for backup
- Set up proper CORS policies for web access

## Cost Considerations

- S3 storage costs: $0.023/GB/month (us-east-1)
- Data transfer costs: $0.09/GB (first 10TB)
- API requests: $0.005 per 1,000 requests
- Use lifecycle policies to manage costs

## Future Improvements

1. **Implement proper migrations**: Use Alembic for all DB changes
2. **Fix test suite**: Update dependencies for compatibility
3. **Add file validation**: Check file types and sizes
4. **Implement resumable uploads**: For large files
5. **Add CDN integration**: For faster file delivery
6. **Backup strategy**: Cross-region replication

---
*Last updated: November 2, 2025*
*Documented issues resolved and setup procedures*</content>
<parameter name="filePath">c:\printerAutomation\printPro\S3_SETUP_GUIDE.md
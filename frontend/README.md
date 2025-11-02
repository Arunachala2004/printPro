# PrintSmart Frontend - Developer Testing Interface

A minimalist web interface for testing the PrintSmart backend APIs during development.

## Features

- **Authentication Testing**: Register, login, logout, and token validation
- **File Management**: Upload files, list files, delete files
- **Job Management**: Create print jobs, view job status, cancel jobs, check queue status
- **Real-time Updates**: Automatic refresh of data after operations

## Setup

1. Ensure the backend is running on `http://localhost:8000`
2. Start the frontend server:
   ```bash
   python serve_frontend.py
   ```
3. Open `http://localhost:3000` in your browser

## Usage

### Authentication Tab
- **Register**: Create a new user account
- **Login**: Authenticate and get access tokens (stored in localStorage)
- **Token Info**: Check current token status and expiration
- **Logout**: Clear tokens and logout

### Files Tab
- **Upload File**: Select and upload a file to the system
- **List Files**: View all uploaded files with metadata
- **Delete File**: Remove files from the system

### Jobs Tab
- **Create Job**: Select a file and create a print job with options
- **List Jobs**: View all print jobs with status and details
- **View Details**: Get full job information
- **Cancel Job**: Cancel pending or processing jobs
- **Queue Status**: Check current queue statistics

## API Integration

The frontend connects to the backend APIs:
- Base URL: `http://localhost:8000`
- Authentication: JWT Bearer tokens
- File uploads: FormData with multipart/form-data
- CORS enabled for cross-origin requests

## Development Notes

- Tokens are stored in localStorage for persistence
- All API calls include proper error handling
- Results are displayed in formatted JSON
- Interface updates automatically after operations
- No external dependencies (vanilla HTML/CSS/JS)

## Troubleshooting

- **CORS errors**: Ensure backend has CORS middleware enabled
- **Connection refused**: Check that backend is running on port 8000
- **Authentication errors**: Verify tokens are valid and not expired
- **File upload issues**: Check file size limits and supported formats
# API Test Data Generator

This tool generates synthetic test data using `Faker` and sends it to an API.

## Setup

1.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Configuration**
    Create a `.env` file in the root directory (copy `.env.example`).
    ```bash
    cp .env.example .env
    ```
    
    Fill in the required variables:
    *   `API_BASE_URL`: Base URL of the target API.
    *   `AUTH_URL`: OAuth2 token endpoint.
    *   `CLIENT_ID`, `CLIENT_SECRET`: OIDC Client credentials.
    *   `USERNAME`, `PASSWORD`: User credentials for authentication.
    *   `SCOPE`: Requested scopes (e.g., `email`).

## Running the Project

Run the main script:
```bash
python main.py
```

## Troubleshooting

*   **401 Unauthorized**: Check your `USERNAME` and `PASSWORD` in `.env`.
*   **Missing URL**: Ensure `API_BASE_URL` is set in `.env`.

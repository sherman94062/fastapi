# FastAPI Demo

A simple FastAPI demo application with Auth0 authentication.

## Setup

### 1. Create a virtual environment
```bash
python -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# Or on Windows: venv\Scripts\activate
```

### 2. Configure environment variables
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your Auth0 configuration
# AUTH0_DOMAIN=your-domain.auth0.com
# AUTH0_AUDIENCE=your-audience-identifier
```

### 3. Install the package
```bash
pip install -e .
```

### 4. Run the server
```bash
uvicorn fastapi_demo.main:app --reload
```

The API will be available at `http://localhost:8000`

## Authentication with Auth0

This application uses Auth0 for OAuth 2.0 authentication. Auth0 handles user authentication and provides JWT (JSON Web Tokens) that verify a user's identity.

### How It Works

1. **Authentication Flow**: Users authenticate with Auth0 (via login page, social login, etc.)
2. **Token Generation**: Auth0 issues a JWT access token containing user claims
3. **Token Validation**: The FastAPI app validates tokens using Auth0's public keys (JWKS)
4. **Protected Routes**: Endpoints decorated with `Depends(validate_token)` require valid tokens

### Setting Up Auth0

If you need to set up your own Auth0 application:

1. **Create an Auth0 Account**: Sign up at [auth0.com](https://auth0.com)
2. **Create an API**:
   - Go to Applications > APIs in your Auth0 dashboard
   - Click "Create API"
   - Set a name and identifier (this becomes your `AUTH0_AUDIENCE`)
   - Select RS256 signing algorithm
3. **Configure Your Application**:
   - Create an application (Machine to Machine or Single Page Application)
   - Authorize it to use your API
   - Note your domain (e.g., `your-tenant.auth0.com`)
4. **Update Environment Variables**:
   ```bash
   AUTH0_DOMAIN=your-tenant.auth0.com
   AUTH0_AUDIENCE=your-api-identifier
   ```

### Getting an Access Token

To test protected endpoints, you need an access token from Auth0:

#### Option 1: Using Auth0 Dashboard (for testing)
1. Go to Applications > APIs > Your API > Test
2. Copy the access token from the "Response" section

#### Option 2: Using curl (Machine to Machine)
```bash
curl --request POST \
  --url https://YOUR_DOMAIN/oauth/token \
  --header 'content-type: application/json' \
  --data '{
    "client_id":"YOUR_CLIENT_ID",
    "client_secret":"YOUR_CLIENT_SECRET",
    "audience":"YOUR_API_AUDIENCE",
    "grant_type":"client_credentials"
  }'
```

### Using Protected Endpoints

Once you have an access token, include it in the Authorization header:

```bash
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  http://localhost:8000/protected
```

Or test in the interactive docs at `http://localhost:8000/docs`:
1. Click the "Authorize" button (lock icon)
2. Enter your token in the format: `Bearer YOUR_ACCESS_TOKEN`
3. Click "Authorize"
4. Try the protected endpoints

### Token Validation

The `auth.py` module handles token validation automatically:
- Fetches Auth0's public keys (JWKS) for signature verification
- Validates token signature, expiration, audience, and issuer
- Caches JWKS to minimize requests to Auth0
- Returns decoded token payload to protected endpoints

## API Documentation

Once the server is running, you can access:
- Interactive API docs: `http://localhost:8000/docs`
- Alternative API docs: `http://localhost:8000/redoc`

## Endpoints

### Public Endpoints
- `GET /` - Welcome message
- `GET /items/{item_id}` - Get item by ID
- `POST /items/` - Create new item

### Protected Endpoints (require Auth0 token)
- `GET /protected` - Access protected resource
- `GET /me` - Get current user information


Budgeting Book Backend

The purpose of this project is to build a foundational tool anyone can use to assist them in tracking their budgets and help better their financial habits.

Flask-based backend API


## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Zaeronis/budgeting-backend
   cd budgeting-backend
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv env
   source env/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python -m flask --app api:create_app run
   ```
   
## Environment Variables

Copy the provided `.env.example` file into a new `.env` file in the root directory of the project, then update the values for your local environment:

```bash
cp .env.example .env
```

> **Note:** Never commit your `.env` file to version control—it contains sensitive secrets and database credentials, and is already excluded in `.gitignore`.

| Variable | Description | Default / Example | Required |
| :--- | :--- | :--- | :--- |
| `JWT_SECRET` | Secret key used to sign and verify JSON Web Tokens. Replace with a strong random string in production. | `change_me` | Yes |
| `DATABASE_URL` | Connection URI for the primary application database (PostgreSQL or SQLite). | `postgresql://user:password@host:5432/dbname` | Yes |
| `TEST_DATABASE_URL` | Isolated database URI used when running automated tests. | `sqlite:///test.db` | No |
| `FLASK_CONFIG` | Application environment configuration (`development`, `testing`, or `production`). | `development` | No |

## Database migrations

This project uses **Flask-Migrate** (Alembic) to manage database schema changes.

Make sure your virtual environment is active and your `.env` is configured before running these commands.

1. Initialize migrations (only needed once, after cloning the repo):

   ```bash
   python -m flask --app api:create_app db init
   ```

2. Generate a new migration after changing models:

   ```bash
   python -m flask --app api:create_app db migrate -m "describe your change"
   ```

3. Apply migrations to the database:

   ```bash
   python -m flask --app api:create_app db upgrade
   ```

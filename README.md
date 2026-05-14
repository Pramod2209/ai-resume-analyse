# AI Resume Analyzer

Serverless resume analyzer built for AWS Lambda + API Gateway with a React + Tailwind frontend.

## Features
- Upload PDF/DOCX resume
- Provide required skills
- ATS score and missing skills
- Instant response (no storage)

## Project Structure
```
resume-analyzer/
	frontend/
		public/
		src/
			components/
			pages/
			services/
			hooks/
			utils/
	backend/
		lambda_function.py
		app/
			routes/
			services/
			parsers/
			ats/
			utils/
			middleware/
			config/
		requirements.txt
		template.yaml
		tests/
	.github/workflows/deploy.yml
	.env.example
```

## Backend (FastAPI on Lambda)

### Local run
```
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API will be available at `http://127.0.0.1:8000`.

### Deploy with AWS SAM (no Docker)
```
cd backend
sam build --template-file template.yaml
sam deploy --guided
```

The API is deployed through API Gateway and Lambda. Resumes are processed in memory only and never stored.

## Frontend (React + Vite)
```
cd frontend
npm install
npm run dev
```

Create a `.env` from [.env.example](.env.example) and set `VITE_API_BASE_URL` to your API Gateway URL.

## CI/CD (GitHub Actions)

The workflow in [.github/workflows/deploy.yml](.github/workflows/deploy.yml) deploys the Lambda using OIDC.
Set these repository secrets:

- `AWS_ROLE_ARN`
- `AWS_REGION`
- `ALLOWED_ORIGINS`

## API

`POST /analyze`

- `resume`: PDF/DOCX file (multipart)
- `required_skills`: comma-separated string

Response includes `ats_score`, `matched_skills`, `missing_skills`, and `suggestions`.

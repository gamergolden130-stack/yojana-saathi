# Yojana Saathi
Campus to Cloud Hackathon (AWS) - Team: <TEAM NAME> | Leader: <NAME>

## Idea Brief
**Problem:** Millions of Indians miss welfare benefits (scholarships, health cover, pensions, housing, loans) because information is scattered, written in English, and eligibility rules are confusing.
**Solution:** Yojana Saathi asks four simple questions (age, income, gender, occupation) and instantly lists the government schemes the user qualifies for, with benefits and step-by-step application instructions translated into Hindi, Telugu, Tamil, Bengali, Marathi or English, and readable aloud for low-literacy users.
**Why it works:** eligibility is decided by a transparent rule engine (accurate, no AI guesswork); AWS handles translation and scale cheaply, so any NGO or panchayat can run it.
**Impact:** reduces middlemen dependence and missed claims; easy to extend with more schemes and states by adding rows to DynamoDB.

## Build Summary (AWS services)
- **Amazon S3 / AWS Amplify Hosting** - static frontend (live prototype URL)
- **Amazon API Gateway (HTTP API)** - public `POST /check` endpoint with CORS
- **AWS Lambda (Python 3.12)** - eligibility rule engine
- **Amazon DynamoDB (on-demand)** - scheme rules and content
- **Amazon Translate** - translates benefits and steps into Indian languages
- **AWS CloudFormation / SAM** - infrastructure as code (`template.yaml`)
- Browser Web Speech API for read-aloud (no cost)
All within AWS Free Tier.

## Deploy
1. `sam build && sam deploy --guided` (note the `ApiUrl` and `TableName` outputs)
2. `python seed.py <TableName>`
3. Paste `ApiUrl` into `API_URL` in `frontend/index.html`
4. Zip the `frontend` folder contents and drag into AWS Amplify (Deploy without Git) to get the prototype URL
5. Push this folder to a public GitHub repo

## Demo video (under 3 min)
0:00 problem (20s) | 0:20 pick Telugu, enter details (30s) | 0:50 results + read aloud (40s) | 1:30 show architecture and AWS console: Lambda, DynamoDB, Translate (60s) | 2:30 impact and close (20s)

## Disclaimer
Scheme rules are simplified for demo purposes; users must confirm eligibility on the official sites.

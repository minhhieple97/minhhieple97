<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cv-header-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/cv-header-light.svg" />
    <img alt="Minh Hiep Le — Interactive Curriculum Vitae Header" src="./assets/cv-header-dark.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="./README.md"><strong>← Back to GitHub Profile</strong></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/minhhieple97"><strong>LinkedIn ↗</strong></a> &nbsp;·&nbsp;
  <a href="mailto:leminhhiep97@outlook.com.vn"><strong>Email ↗</strong></a>
</p>

---

### Professional Summary

Senior Full-Stack Engineer with **7+ years of experience** and deep backend specialization in **Node.js, TypeScript, Python, AWS Serverless, and distributed systems design**. Proven track record of leading end-to-end product delivery, building high-throughput event-driven platforms (`1,000+ RPS`, `200,000+ daily events`), designing production **RAG/LLM and automated AI evaluation pipelines**, cutting AWS operational spend by **40%**, and shipping security-hardened, thoroughly tested software at scale.

---

### Quantified Impact at Scale

| Production System | Verified Scale | Key Engineering Outcome |
| :--- | :--- | :--- |
| **Cloud-Native Tracking Platform** | `1,000+ events/sec` | Modernized legacy EC2 fleet to serverless AWS; **reduced AWS operational costs by 40%** |
| **Enterprise Payroll Data Pipeline** | `80,000+ employees` · `200,000+ daily events` | Event-driven sync with concurrency control, idempotency, DLQ, and incremental recovery |
| **Serverless Daily Booster & Streak** | `1,000+ concurrent burst` · `5,000+ active users` | Stateless idempotent queue workflows with **99.9% reward distribution accuracy** |
| **HR Asset Management & AI SDLC** | `10,000+ employees` · `3-person team lead` | Automated Slack → Jira → AI PR generation gated by GitHub Actions lint, test, and build |
| **klarva AI Content Platform** | `1,000+ users` | Product Engineer owning AWS, RAG/LLM, evals & web app; **passed Startup SG Tech FEP** |
| **Real-Time Support Infrastructure** | `10,000 requests/day` | Scalable WebSocket + NestJS + MongoDB real-time case tracking and triage |

---

### Professional Experience

#### Senior Full-Stack Engineer — **The Digital Group**
`Hanoi, Vietnam` · `07/2023 – Present`

- **Product Engineer — klarva AI Content Strategy Platform (`1,000+ users` · Passed Startup SG Tech Final Evaluation Panel):**
  - Owned end-to-end system design, AWS infrastructure, backend data pipelines, and fullstack web delivery (`React`, `TypeScript`, `Vite`, `TanStack Query`, `Python`).
  - Architected asynchronous, event-driven workflows using `Boto3`, `AWS Lambda`, `Step Functions`, `ECS Fargate`, `DynamoDB`, `SQS`, `EventBridge`, `CloudFront`, and `Terraform` with idempotency, distributed locking, scale-to-zero workers, and runtime configuration.
  - Built multi-provider LLM agent workflows, vector-based semantic retrieval (feedback-driven RAG), versioned context memory, and automated A/B prompt evaluation pipelines tracking quality, cost, and schema compliance.
  - Enforced least-privilege IAM, multi-tenant authorization, hardened auth/session lifecycles, web security headers, and multi-layer verification (`pytest`, `Jest`, API/IaC contract tests, cross-device `Playwright` E2E, isolated local E2E testing).
- **Engineering Team Lead — HR Asset Management Module (`10,000+ employees`):**
  - Led a 3-person engineering team from business requirements and system design through fullstack implementation, testing, deployment, monitoring, and post-release support.
  - Designed an AI-assisted SDLC workflow capturing Slack requests into Jira tickets and triggering automated PR generation (`Codex`) validated by GitHub Actions linting, testing, and build gates before developer review.
- **High-Volume Payroll Data Processing (`80,000+ employees` · `~200,000+ daily events`):**
  - Architected an event-driven attendance and working-hour synchronization pipeline (`NestJS`, `RabbitMQ`, `Redis`) with explicit concurrency control, retries, idempotency, and dead-letter handling.
  - Built incremental synchronization and recovery mechanisms to keep payroll consistent under delayed or corrected check-in/check-out records.
- **Serverless Daily Booster & Streak Engine (`5,000+ active users` · `1,000+ concurrent burst`):**
  - Architected stateless, fault-tolerant workflows (`AWS CDK`, `Lambda`, `AppSync`, `EventBridge`, `SQS`, `DynamoDB`) handling daily reset bursts with **99.9%** idempotent reward distribution.

---

#### Backend Engineer — **Audience Serv**
`Hanoi, Vietnam` · `08/2021 – 07/2023`

- Led end-to-end modernization of a legacy EC2-based tracking platform into a cloud-native serverless AWS architecture consistently processing **`1,000+ events per second`**.
- Decoupled latency-sensitive redirect operations (`AWS Lambda`, `DynamoDB`, `CloudFront`) from high-throughput asynchronous event ingestion and analytics (`Kinesis Data Streams`, `Kinesis Data Firehose`, `S3`, `Redshift`).
- Drove infrastructure optimization initiatives that **reduced AWS operational costs by 40%** while improving horizontal scalability, reliability, and maintainability.

---

#### Backend Engineer — **Finhay**
`Hanoi, Vietnam` · `10/2019 – 08/2021`

- Designed and implemented scalable real-time customer support messaging (`NestJS`, `WebSocket`, `MongoDB`, `PM2`) handling up to **`10,000 support requests per day`**.
- Built an event-driven savings deposit renewal and scheduled maturity engine (`Express.js`, `AWS SQS`, `EventBridge`, `MongoDB`) serving **`2,000+ users`** with idempotent transactions and failure recovery.

---

### Technical Skills

| Area | Stack & Capabilities |
| :--- | :--- |
| **Languages** | TypeScript, Python, JavaScript, C#, SQL |
| **Backend & APIs** | Node.js, NestJS, FastAPI, Express.js, REST, GraphQL, AWS AppSync, gRPC, WebSocket, Stripe |
| **Architecture & Scale** | Distributed Systems, Event-Driven & Serverless Architecture, Idempotency, Distributed Locking, Burst Handling, Real-Time Systems |
| **AWS Cloud** | Lambda, API Gateway, ECS Fargate, Step Functions, EventBridge, SQS, AppSync, Kinesis, DynamoDB, S3, ECR, Redshift, Cognito, CloudFront, CloudWatch |
| **Data & Messaging** | PostgreSQL, DynamoDB, MongoDB, Redis, Elasticsearch, Redshift, RabbitMQ, Supabase, Prisma, Drizzle |
| **Frontend** | React, Next.js, Vite, TanStack Query, Zustand, Redux, Tailwind CSS, MUI |
| **AI, RAG & Eval** | Multi-Provider LLMs, AI Agents, RAG, Embeddings, Vector Search, Context Memory, A/B Prompt Evals, LangChain, Codex, Claude Code |
| **DevOps, Security & Testing** | Terraform, AWS CDK, Docker, GitHub Actions, Least-Privilege IAM, Auth & Web Security, Playwright E2E, Pytest, Jest, Contract Testing, Puppeteer |

---

### Side Project

- **[Anything To Short](https://anything-to-short.pages.dev)** — Built an AI video studio that turns books, posts, and podcasts into narrated vertical videos (`Next.js`, `TypeScript`, `SQLite`, `BullMQ`, `Redis`, `Remotion`).
  - Designed the pipeline around the voiceover: it is recorded first, and its word-level timestamps set when each cut, picture, and sound lands.
  - Constrained model output in code: the formatting step returns line numbers instead of text, so it cannot change a word of the script, and a scene plan that breaks a rule goes back to the model.
  - Split the work across seven job queues, so a slow render never holds up a voiceover, and covered it with **`10,000+ tests`** that use local fakes for every outside service.

---

### Certifications & Education

- **Certification:** AWS Certified Solutions Architect – Associate
- **Education:** Bachelor of Science in Information Systems and E-Commerce — Vietnam University of Commerce, Hanoi, Vietnam (`09/2015 – 11/2019`)

---

<p align="center">
  <a href="./README.md"><strong>← Back to GitHub Profile</strong></a>
</p>

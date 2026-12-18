Saurabh Ranjan
+91-8789810460 | rjnsaurabh143@gmail.com | linkedin.com/in/saurabh-ranjan-504235217/ | github.com/Saurabh1443

Experience
Data Axle Solutions | Software Engineer July 2023 – Present
Pune, Maharashtra

Order Approval System | React, Python, Django, PostgreSQL, Temporal, SQS, SNS, Okta
• Built an in-house human-in-the-loop approval platform replacing a third-party vendor, reducing licensing costs
by 50%.
• Implemented T emporal-based approval workflowswith configurable steps and branching, publishing outcomes
through A WS SNS.
• Developed multi-level approvals with ANY/ALL policies , delegation, and deadline reminders using Temporal
signals and timers; prevented concurrent-approval conflicts with pessimistic locking and unique constraints.
• Built REST APIs for request creation, approval, and search, secured with Okta authentication, RBAC, and
request-level authorization; persisted decisions and comments for auditability.
• Ensured idempotent workflow initiation by using Request IDs as Temporal workflow IDs, and built a reconciler
to recover from failed workflow starts.
Sales Enablement Portal | React, Python, Django, A WS S3, Okta, Redis, DuckDB, Docker

• Developed a Sales Enablement Portal integrating CRM, order, subscription, billing, and customer interaction
data into a single view of customer accounts for sales person.
• Implemented daily account prioritization surfacing overdue payments, order issues, and pending follow-ups,
reducing manual effort by 40–50%.
• Built a Django-based data pipeline to incrementally process daily S3 data into Parquet and precompute
account-prioritization metrics using configurable business rules.
• Integrated DuckDB with Django to query Parquet datasets directly from A WS S3, adding offset-based pagination
and Redis caching to cut API latency and redundant queries.
• Implemented Okta auth with RBAC and versioned business rules in S3, letting SuperAdmins update rules while
preserving history.

Technical Skills
Languages: Python, SQL, JavaScript.
Frameworks: Django, Django REST Framework, Celery, React.
Data & Storage : PostgreSQL, Redis, DuckDB, Parquet, A WS S3.
Cloud & Infra : A WS (S3, SQS, SNS, EC2), Kafka, Docker, Temporal, Prometheus, Grafana.
Concepts: REST API design, event-driven architecture, websocket, caching, idempotency, RBAC (Okta).
Education
Jai Narain College of T echnology , Bhopal, India Aug 2019 – June 2023
Bachelor of Technology in Computer Science GPA: 8.8/10.0
Projects
Monitoring and Observability Platform| React, Python, Django, PostgreSQL, Redis, Celery, SSE
• Built a scalable monitoring and observability system to track API health and performance in near real time.
• Designed asynchronous metric-collection pipelines using Celery and Celery Beat, with scheduled execution and
exponential-backoff retries for reliable data collection.
• Implemented real-time dashboards using Server-Sent Events (SSE) for uptime, latency, throughput, and error
rates, plus email alerts on API failures for faster root-cause analysis.
• Implemented automated token refresh to handle expiring authentication tokens and ensure uninterrupted
monitoring.
• Implemented role-based access control (RBAC) for mutations on monitored APIs.
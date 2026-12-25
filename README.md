# Muhammad Qasim

**Senior Staff Site Reliability Engineer at Nylas** · Toronto, Canada

Seeking Forward Deployed Engineer or AI Infrastructure Engineer roles in Toronto or remote within Canada.

[Contact on LinkedIn](https://www.linkedin.com/in/mqasimca) · [GitHub](https://github.com/mqasimca) · [PDF résumé](resume.pdf) · [Structured résumé](resume.json)

I build tools that help developers integrate APIs and diagnose production problems. I created the original Nylas CLI in Go and traced memory growth in production services to metrics instrumentation and an OpenTelemetry SDK issue. My Rust tools investigate Kubernetes incidents, benchmark LLM inference and verify code citations.

## Selected engineering work

### [IncidentPilot · Can a restart explain an earlier outage?](case-studies/incidentpilot.md)

I built a read-only Rust tool that correlates Prometheus metrics with Kubernetes events. In a local lab, I reproduced two checkout failures that both returned HTTP 503 and verified recovery after each rollback.

[Source code](https://github.com/mqasimca/incidentpilot) · [Blind replay study](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/docs/benchmarks/README.md) · [Kubernetes lab](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/lab/README.md) · [Validator replay test](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/src/benchmark.rs)

### [inferwhy · How latency metrics hid a missed request](case-studies/inferwhy.md)

I built a Rust CLI to test streaming LLM APIs. On a local two-slot llama.cpp server at five requests per second, the client completed 149 of 150 requests at a concurrency limit of two. At four, it completed 300 of 300 across two 30-second trials.

[Source code](https://github.com/mqasimca/inferwhy) · [Capacity study and reproduction steps](https://github.com/mqasimca/inferwhy/blob/v1.0.0/docs/study.md) · [Version 1.0.0 release](https://github.com/mqasimca/inferwhy/releases/tag/v1.0.0)

### [Nylas CLI · When the keyring is unavailable](case-studies/nylas.md)

I created the original Nylas CLI in Go for email, calendars, contacts and webhooks. I separated credential storage from command logic so developers could test how commands handle missing credentials without a live account.

[Source code](https://github.com/nylas/cli) · [Original repository](https://github.com/mqasimca/nylas) · [SecretStore interface](https://github.com/mqasimca/nylas/blob/19be9a16742ceb1ff60387ff531901aaf8954566/internal/ports/secrets.go) · [Release workflow](https://github.com/mqasimca/nylas/blob/19be9a16742ceb1ff60387ff531901aaf8954566/.github/workflows/release.yml)

### [RepoWitness · Can an agent trust an old citation?](case-studies/repowitness.md)

I built a local CLI and Model Context Protocol (MCP) server that let coding agents check a claim against source code and inspect the revision behind the answer.

[Source code](https://github.com/mqasimca/repowitness) · [Index architecture](https://github.com/mqasimca/repowitness/blob/fb3e89c3fab31e850fce28953e67f3ef5aaded46/docs/architecture.md) · [Review tests](https://github.com/mqasimca/repowitness/blob/fb3e89c3fab31e850fce28953e67f3ef5aaded46/crates/repowitness-local/src/memory_revalidation/tests/reviews.rs)

## Technical writing

- [Shadow-test a new AI email agent on live threads with Nylas](https://dev.to/mqasimca/shadow-test-a-new-ai-email-agent-on-live-threads-with-nylas-2mjd) — Compare a candidate agent’s decisions with the live workflow while keeping it from sending email.
- [Build a support triage agent that owns its own inbox](https://dev.to/mqasimca/build-a-support-triage-agent-that-owns-its-own-inbox-2aml) — Classify incoming support requests, route them by policy and keep replies in the original thread.
- [Make your email agent idempotent against duplicate webhooks](https://dev.to/mqasimca/make-your-email-agent-idempotent-against-duplicate-webhooks-521f) — Choose a deduplication key and record it atomically so a retried webhook doesn’t trigger a second reply.
- [Sync a mailbox into your own database with Nylas](https://dev.to/mqasimca/sync-a-mailbox-into-your-own-database-with-nylas-1mhe) — Backfill a mailbox with cursor pagination, then use webhooks to keep a local database current.

[More articles on DEV](https://dev.to/mqasimca)

## Experience

### Nylas · Senior Staff Site Reliability Engineer · 2023 – Present

- Created and maintained the original Nylas CLI in Go. Developers could authenticate, manage email and calendars, query contacts and configure webhooks from the terminal.
- Built backend features for Nylas Agent Account, integrating SMTP and calendar services into the new product.
- Developed AI-assisted QA workflows that helped engineers find and resolve product bugs before customers reported them.
- Led an investigation into memory growth across production Go services. Traced it to metrics instrumentation and an OpenTelemetry SDK issue, helping reduce the number of Kubernetes pods needed.
- Built and managed Argo CD for Kubernetes deployments on AWS and Google Cloud. Troubleshot production deployments and led work to improve platform reliability.
- Moved metrics from New Relic to Grafana and self-hosted ClickHouse, lowering costs while keeping production monitoring and alerts running.

### Nylas · Staff Site Reliability Engineer · Mar 2021 – Jun 2023

- Built and managed Nylas’s Google Cloud infrastructure with Terraform and supported Kubernetes deployments on GKE and EKS.
- Reduced cloud costs by moving workloads that could tolerate interruptions to preemptible Google Cloud VMs.
- Wrote Go services and operational automation. Used application and operating system telemetry to investigate performance problems and tune services.
- Implemented HashiCorp Vault for secrets management and deployed highly available Prometheus monitoring with Thanos to deduplicate metrics across replicas.
- Contributed to system design and capacity planning for services running on AWS and Google Cloud.

### Air-Tek · Senior Cloud Infrastructure Engineer (Team Lead) · Nov 2018 – May 2021

- Led infrastructure delivery across AWS accounts using Terraform. Worked with stakeholders on cloud strategy, engineering procedures and team training.
- Wrote Go functions on AWS Lambda to automate operations across accounts in AWS Organizations.
- Built versioned machine images with Packer and used Jenkins and Terraform to promote tested images across environments.
- Managed EKS clusters, EC2 workloads and networking with Transit Gateway. Implemented access controls with IAM, threat detection with GuardDuty and auditing with CloudTrail.
- Used Terraform to provision RabbitMQ, IBM MQ and MongoDB alongside Consul and Vault.
- Automated daily maintenance with PowerShell and wrote EC2 user data scripts to configure instances at launch.

### ADESA · DevOps · Oct 2017 – Nov 2018

- Operated serverless applications across AWS accounts, managing Lambda, API Gateway, networking, databases and IAM permissions.
- Built Jenkins pipelines in Groovy for Docker deployments. Created machine images with Packer and Ansible and managed Datadog monitoring as code.
- Used AWS Systems Manager to configure deployments and maintained Nexus for build artifacts.
- Connected application networks through VPC peering and managed Kinesis streams and Redis across AWS accounts.

### Allied Technical Services · DevOps · Nov 2016 – Sep 2017

- Designed multi-region AWS infrastructure for a SaaS platform with Terraform, including autoscaling, load balancing, databases and network controls.
- Operated Docker clusters with Nomad and Consul. Set up Vault for secrets and centralized application logs in Elasticsearch.
- Automated Docker builds, registry management and releases with GitLab CI and built machine image pipelines with Packer and Ansible.
- Configured Weave for communication between containers and Fabio to route requests to services in the Docker cluster.
- Designed the release strategy and built a centralized logging system with Fluentd, Elasticsearch and Kibana.

### WebCanada · System Administrator · Jun 2015 – Sep 2016

- Supported Red Hat, CentOS and Ubuntu servers, VMware and network storage. Diagnosed DNS, VPN, NFS and Apache issues on call.
- Automated backups, recovery and DNS migrations with Bash and supported MySQL and Elasticsearch.
- Managed servers in Rackspace Cloud and worked with developers to roll out website changes across development, test and production.
- Monitored CPU, memory, storage and network usage on VMware ESX hosts and virtual machines. Managed snapshots and configured Linux software RAID with mdadm.

### WebSouls · System Administrator · Jun 2011 – May 2015

- Administered Linux, FreeBSD and Solaris hosting environments, including DNS, email, web servers, storage and networking.
- Investigated incidents across data centers, automated maintenance and backups, and maintained network and application security tools.
- Ran DNS with BIND, managed mail delivery with Postfix and Exim, and troubleshot spam filtering for hosted email customers.
- Maintained Apache, Nginx and IIS web servers and tuned MySQL and SQL Server databases across Linux and Windows environments.

## Tools and technologies

| Area | Tools and technologies |
| --- | --- |
| Languages and scripting | Go, Rust, Bash, PowerShell, Groovy |
| AI and developer tools | LLM inference benchmarking, llama.cpp, vLLM, Model Context Protocol (MCP), REST APIs, CLI development |
| Cloud and containers | AWS, Google Cloud (GCP), Kubernetes (EKS, GKE), Docker, Nomad, LXD |
| Infrastructure and configuration | Terraform, Packer, Ansible, Puppet, Consul, HashiCorp Vault |
| Networking and security | AWS IAM, GuardDuty, CloudTrail, WAF, KMS, Transit Gateway, VPC peering |
| Build and deployment | Argo CD, Jenkins, GitLab CI/CD, AWS CodeBuild, Azure Pipelines, Nexus |
| Observability | Go performance profiling, OpenTelemetry, Prometheus, Thanos, Grafana, ClickHouse, Datadog, New Relic |
| Logging and search | Elasticsearch, Fluentd, Kibana |
| Messaging and streaming | RabbitMQ, IBM MQ, Google Cloud Pub/Sub, Amazon Kinesis |
| Databases and caching | PostgreSQL, MySQL, SQL Server, MongoDB, Redis |
| Systems and virtualization | Linux, FreeBSD, Solaris, Windows Server, VMware ESXi, KVM, Xen, Hyper-V |

## Certifications by year earned

- HashiCorp Vault Associate (2021)
- AWS Security – Specialty (2019)
- AWS DevOps Engineer – Professional (2019)
- AWS Solutions Architect – Professional (2018)
- AWS SysOps Administrator – Associate (2018)
- AWS Developer – Associate (2018)
- AWS Solutions Architect – Associate (2018)

[Contact on LinkedIn](https://www.linkedin.com/in/mqasimca) · [Machine-readable index](llms.txt)

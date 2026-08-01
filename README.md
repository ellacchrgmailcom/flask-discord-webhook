# 🚀 Cloud-Native DevOps CI/CD Platform

### Automated Deployment of a Dockerized Flask Application with Jenkins, Docker Hub, Ansible, AWS EC2, SQLite, and Discord

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?logo=jenkins&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-Automation-EE0000?logo=ansible&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2-FF9900?logo=amazonaws&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-Webhook-5865F2?logo=discord&logoColor=white)

---

## 📖 Project Overview

This project demonstrates a complete CI/CD pipeline for a Dockerized Flask web application.

The application allows users to submit a message through a browser. Each message is sent to a Discord channel through a secure webhook and stored in an SQLite database.

The deployment process is automated with Jenkins, Docker, Docker Hub, Ansible, and AWS EC2.

The project was implemented and tested end to end, including source control, Docker image creation, registry authentication, secure credential management, SSH connectivity, automated deployment, application testing, database validation, and Discord integration.

---

## ✨ Main Features

- Dockerized Flask web application
- Automated Jenkins pipeline
- Versioned Docker images using the Jenkins build number
- Docker Hub image publishing
- Automated deployment with Ansible
- AWS EC2 application hosting
- Secure SSH authentication
- Secure Discord webhook injection
- SQLite message storage
- End-to-end deployment validation

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    A[Developer] -->|Git Push| B[GitHub Repository]
    B --> C[Jenkins Pipeline]

    C --> D[Build Docker Image]
    D --> E[Push Image to Docker Hub]

    C --> F[Test SSH with Ansible]
    F --> G[Deploy with Ansible]

    E --> G
    G --> H[AWS EC2 Application Server]
    H --> I[Docker Container]
    I --> J[Flask Application]

    J --> K[(SQLite Database)]
    J --> L[Discord Webhook]
```

---

## 🔄 CI/CD Workflow

```mermaid
sequenceDiagram
    participant Developer
    participant GitHub
    participant Jenkins
    participant DockerHub
    participant Ansible
    participant EC2
    participant Discord

    Developer->>GitHub: Push code changes
    Jenkins->>GitHub: Checkout repository
    Jenkins->>Jenkins: Build Docker image
    Jenkins->>DockerHub: Push versioned image
    Jenkins->>Ansible: Run SSH connectivity test
    Jenkins->>Ansible: Run deployment playbook
    Ansible->>EC2: Pull new Docker image
    Ansible->>EC2: Replace old container
    EC2->>Discord: Send application message
```

---

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Application backend |
| Flask | Web framework |
| SQLite | Message database |
| Docker | Application containerization |
| Docker Hub | Docker image registry |
| Jenkins | CI/CD automation |
| Ansible | Remote deployment automation |
| AWS EC2 | Cloud infrastructure |
| Git | Version control |
| GitHub | Source code repository |
| Discord Webhook | External message integration |

---

## 📁 Project Structure

```text
.
├── .github/
├── custom-jenkins/
│   └── Dockerfile
├── templates/
├── app.py
├── Dockerfile
├── Jenkinsfile
├── deploy-playbook.yml
├── inventory.ini
├── messages.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Jenkins Pipeline Stages

The Jenkins pipeline performs the following stages:

### 1. Checkout

Retrieves the latest version of the project from the GitHub branch:

```text
BEN-DRILLING
```

### 2. Build Docker Image

Builds the Flask application image with two tags:

```text
500prella/flask-discord-webhook:<BUILD_NUMBER>
500prella/flask-discord-webhook:latest
```

### 3. Docker Login

Authenticates to Docker Hub through Jenkins Credentials.

### 4. Push Docker Image

Pushes both the versioned image and the `latest` image to Docker Hub.

### 5. Test SSH with Ansible

Runs an Ansible ping test against the application server.

### 6. Deploy with Ansible

Runs the deployment playbook, which:

- ensures Docker is running
- pulls the new Docker image
- removes the old application container
- starts the new container
- exposes port `5000`
- injects the Discord webhook as an environment variable

---

## 🔐 Jenkins Credentials

Sensitive values are not stored in the GitHub repository.

The following Jenkins Credentials are used:

| Credential ID | Type | Purpose |
|---|---|---|
| `dockerhub-creds` | Username with password | Docker Hub authentication |
| `ec2-ssh-key` | SSH username with private key | SSH access to the application server |
| `discord-webhook-url` | Secret text | Discord webhook injection |

This keeps passwords, private keys, and webhook URLs outside the source code.

---

## ☁️ AWS Infrastructure

The project uses two separate Ubuntu EC2 instances.

### Jenkins Server

Runs:

- Jenkins
- Docker
- Git
- Ansible
- OpenSSH client

### Application Server

Runs:

- Docker Engine
- Flask application container
- SQLite database
- Discord webhook integration

The Jenkins server connects to the application server using the private AWS network and SSH credentials.

---

## 🐳 Docker Deployment

The application is packaged into a Docker image based on Python 3.11.

The deployed container exposes:

```text
5000:5000
```

The application is accessible through:

```text
http://<APPLICATION_SERVER_PUBLIC_IP>:5000
```

Each successful Jenkins build creates a new versioned Docker image.

Example:

```text
500prella/flask-discord-webhook:9
```

---

## 🤖 Ansible Deployment

The Ansible inventory defines the application server:

```ini
[app]
app-server ansible_host=<PRIVATE_IP> ansible_user=ubuntu
```

The deployment playbook performs the following actions:

1. Starts and enables Docker.
2. Pulls the required Docker image.
3. Removes the previous container.
4. Starts a new container.
5. Maps application port `5000`.
6. Injects the Discord webhook environment variable.

---

## 💾 SQLite Database

The Flask application stores submitted messages in:

```text
messages.db
```

The database was validated both locally and inside the deployed Docker container.

The project confirmed that the database file exists and can be queried using Python's built-in `sqlite3` module.

---

## 💬 Discord Integration

The application sends submitted messages to Discord through a webhook.

The webhook URL is stored as a Jenkins Secret Text credential and is passed securely through Jenkins and Ansible into the Docker container.

This avoids exposing the webhook URL in GitHub.

---

## 🧪 Validation Strategy

The project was not considered complete after a successful pipeline alone.

Each part was tested independently:

| Validation | Result |
|---|:---:|
| GitHub checkout | ✅ |
| Docker image build | ✅ |
| Docker Hub login | ✅ |
| Docker image push | ✅ |
| SSH connectivity | ✅ |
| Ansible ping | ✅ |
| Ansible deployment | ✅ |
| EC2 container status | ✅ |
| Flask application access | ✅ |
| SQLite database access | ✅ |
| Discord message delivery | ✅ |
| Jenkins pipeline completion | ✅ |

---

## ✅ Final Result

The final pipeline completed successfully and produced an end-to-end automated deployment:

```text
GitHub
   ↓
Jenkins
   ↓
Docker Build
   ↓
Docker Hub
   ↓
Ansible
   ↓
AWS EC2
   ↓
Flask Container
   ↓
SQLite + Discord
```

A code update can be committed and pushed to GitHub, built by Jenkins, pushed to Docker Hub, and deployed automatically to the application server.

---

## 🛠️ Challenges and Solutions

| Challenge | Solution |
|---|---|
| Jenkins did not recognize Declarative Pipeline syntax | Installed the required Jenkins Pipeline plugins |
| Jenkins could not access the Docker socket | Added the Docker socket group to the Jenkins container |
| Docker Hub authentication failed | Created and configured a Docker Hub personal access token |
| Jenkins lost the build process during Docker builds | Investigated Jenkins restart behavior |
| Jenkins ran out of memory | Added a permanent 2 GB Linux swap file |
| SSH to the public EC2 address timed out | Switched Ansible to the private EC2 address |
| Application container had no Discord webhook | Added a Jenkins Secret Text credential and passed it through Ansible |
| Pipeline succeeded but application integration failed | Validated logs, environment variables, SQLite, and Discord separately |

---

## 🔍 Engineering Highlights

This project included real infrastructure troubleshooting rather than only a successful demonstration path.

The implementation required diagnosing and resolving:

- Linux memory exhaustion
- Jenkins Java process termination
- Docker daemon permissions
- Docker Hub authentication
- Jenkins plugin dependencies
- AWS Security Group rules
- public and private EC2 networking
- SSH key authentication
- Ansible inventory configuration
- Docker environment variable injection
- application and integration validation

Each problem was tested, isolated, corrected, and validated before continuing.

---

## 🎓 Lessons Learned

This project provided practical experience with:

- building a declarative Jenkins pipeline
- managing the Docker image lifecycle
- deploying applications with Ansible
- working with multiple AWS EC2 servers
- storing secrets in Jenkins Credentials
- debugging Linux and Docker failures
- validating cloud networking and SSH access
- testing SQLite inside a running container
- integrating an external service securely
- verifying every stage of a CI/CD workflow

The most important lesson was that successful automation requires continuous validation. Testing each component separately made it possible to identify the exact source of every failure.

---

## 📸 Recommended Screenshots

Add screenshots of:

1. Jenkins successful pipeline
2. Docker Hub image tags
3. AWS EC2 instances
4. Flask application in the browser
5. Discord message from the application
6. SQLite database output

Suggested folder:

```text
screenshots/
├── jenkins-success.png
├── dockerhub-tags.png
├── aws-ec2.png
├── flask-application.png
├── discord-message.png
└── sqlite-database.png
```

Example Markdown:

```markdown
![Jenkins Pipeline Success](screenshots/jenkins-success.png)
```

---

## 🚀 Future Improvements

Possible future improvements include:

- automatic pipeline triggering with a GitHub webhook
- HTTPS termination with Nginx
- automated application tests before deployment
- persistent external database storage
- Docker Compose support
- infrastructure provisioning with Terraform
- monitoring with Prometheus and Grafana
- deployment rollback support
- Kubernetes deployment

---

## 👩‍💻 Author

**Ella Ben Nahum Shner**

Cloud and DevOps Learning Project  
2026
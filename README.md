# Risk Ledger: Loan Default Prediction

## Project Overview

Risk Ledger is a containerized machine learning application designed to estimate the probability of loan default using business and financial characteristics.

The application integrates a Random Forest classification model, a FastAPI backend, and a React-based web interface. Users can submit hypothetical loan applications and receive a predicted probability of default alongside a risk classification.

This project explores the practical application of agentic AI in software development, machine learning integration, application recovery, security review, and containerized deployment.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Backend and machine learning |
| scikit-learn | Random Forest classification |
| pandas | Input data transformation |
| Joblib | Model serialization and loading |
| FastAPI | REST API development |
| Uvicorn | ASGI web server |
| Pydantic | Input validation |
| React | Web application frontend |
| JavaScript, HTML, CSS | Web interface |
| Dockerfile | Container image configuration |
| Podman | Container image construction and execution |
| Kali Linux | Local deployment and testing environment |
| Git and GitHub | Version control and project distribution |
| Manus AI | Agentic AI-assisted software development |

## Key Features

- Random Forest-based loan default prediction.
- Interactive web interface for submitting loan applications.
- REST API for programmatic inference.
- Probability-based risk classification.
- Server-side input validation.
- Automated Swagger API documentation.
- Application and container health checks.
- Reproducible container build configuration.
- Local virtual machine deployment.

## Application Architecture

The application consists of four primary components:

1. **Frontend:** A React-based web interface that collects business and financial information and submits prediction requests.
2. **Backend:** A FastAPI application that validates incoming requests, processes input data, and returns model predictions.
3. **Machine Learning Model:** A serialized Random Forest classifier loaded using Joblib.
4. **Container Environment:** A Linux-based container configured through a Dockerfile and executed using Podman.

The application follows the workflow:

User Input → Web Interface → REST API → Input Validation → Data Transformation → Random Forest Model → Prediction Response

## Machine Learning Methodology

The application utilizes a Random Forest classifier to estimate the probability of loan default.

Random Forest is an ensemble learning algorithm that combines predictions from multiple decision trees. It is capable of capturing nonlinear relationships and interactions between explanatory variables while reducing the risk of overfitting associated with individual decision trees.

### Model Inputs

| Variable | Description |
|---|---|
| BusinessAge | Age of the business in years |
| AnnualRevenue | Annual business revenue |
| Employees | Number of employees |
| IndustrySector | Industry classification |
| CreditScore | Credit score between 300 and 850 |
| MissedPaymentsLastYear | Number of missed payments during the previous year |
| OwnerExperience | Business owner's experience in years |
| RequestedLoanAmount | Requested loan amount |

### Classification Threshold

The application utilizes a classification threshold of 0.5.

- **Default Risk:** Predicted probability of default greater than or equal to 0.5.
- **Lower Risk:** Predicted probability of default below 0.5.

The API returns the predicted probability, binary classification, model name, model version, classification threshold, and a disclaimer.

## API Documentation

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web application interface |
| GET | `/health` | Application and model health status |
| POST | `/predict` | Generate a loan default prediction |
| GET | `/docs` | Interactive Swagger API documentation |
| GET | `/redoc` | Alternative API documentation |
| GET | `/openapi.json` | OpenAPI specification |

### Example Prediction Request

Submit the following JSON payload to the `/predict` endpoint:

    {
        "BusinessAge": 10,
        "AnnualRevenue": 500000,
        "Employees": 25,
        "IndustrySector": "Retail",
        "CreditScore": 720,
        "MissedPaymentsLastYear": 0,
        "OwnerExperience": 12,
        "RequestedLoanAmount": 100000
    }

The application validates the submitted values before passing them to the model for inference.

## Installation and Execution

### Prerequisites

- Git
- Docker or Podman
- Internet connection for downloading the base image and Python dependencies

### Clone the Repository

    git clone https://github.com/williamfmurphyiii/loan-default-prediction.git
    cd loan-default-prediction

### Build Using Docker

    docker build -t loan-default-app:2.0 .

### Run Using Docker

    docker run --rm -d --name loan-default-test -p 127.0.0.1:8000:8000 loan-default-app:2.0

### Build Using Podman

When using Podman, specify the Docker image format to preserve the Dockerfile's health-check configuration.

    podman build --format docker -t loan-default-app:2.0 .

### Run Using Podman

    podman run --rm -d --name loan-default-test -p 127.0.0.1:8000:8000 loan-default-app:2.0

### Access the Application

Open a web browser on the container host and navigate to:

- Web interface: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health endpoint: http://127.0.0.1:8000/health

### Verify Container Health

Using Docker:

    docker inspect --format '{{.State.Health.Status}}' loan-default-test

Using Podman:

    podman healthcheck run loan-default-test
    podman inspect --format '{{.State.Health.Status}}' loan-default-test

### Stop the Application

Using Docker:

    docker stop loan-default-test

Using Podman:

    podman stop loan-default-test

## Repository Structure

    loan-default-prediction/
    ├── README.md
    ├── Dockerfile
    ├── app.py
    ├── entrypoint.sh
    ├── requirements.txt
    ├── artifacts/
    │   └── loan_default_model.joblib
    └── web/
        ├── index.html
        └── assets/
            ├── index-CPTwuYqj.css
            └── index-Cr_THHZt.js

## Development Approach

This project utilized Manus AI, a general-purpose autonomous AI agent, to explore the practical capabilities of agentic AI in software development.

Manus AI generated application code, project files, and machine learning application components. The resulting application was deployed within a locally hosted Linux virtual machine.

Following the original deployment, the application files were recovered from an exported container image. The container build configuration was reconstructed using image metadata and build history, allowing the application to be rebuilt without relying on the original container image.

The reconstructed application was subsequently reviewed, modified, rebuilt, and functionally tested.

## Personal Contributions

- Utilized agentic AI to facilitate the development of an end-to-end machine learning application.
- Deployed the application within a locally hosted Linux virtual machine.
- Analyzed container image metadata, manifests, filesystem layers, and build history.
- Recovered backend source code, frontend assets, Python dependencies, and serialized model artifacts from an exported container image.
- Reconstructed the Dockerfile using the original image's build history.
- Reviewed backend implementation and identified potential security and functionality issues.
- Implemented path validation to mitigate potential directory traversal vulnerabilities.
- Corrected API route ordering to prevent the frontend fallback route from intercepting health-check requests.
- Removed unnecessary development and analytics integrations.
- Rebuilt and deployed the reconstructed application using Podman.
- Resolved container health-check compatibility issues between OCI and Docker image formats.
- Conducted end-to-end functional testing.
- Established a GitHub repository for project documentation and distribution.

## Testing and Validation

The reconstructed application was successfully built and tested using Podman within a locally hosted Kali Linux virtual machine.

| Test | Result |
|---|---|
| Container image construction | Passed |
| Container startup | Passed |
| Frontend rendering | Passed |
| Prediction form submission | Passed |
| Lower-risk classification | Passed |
| Default-risk classification | Passed |
| Application health endpoint | Passed |
| Swagger API documentation | Passed |
| Container health check | Passed |

These tests validate application functionality, container configuration, and integration between the frontend, backend, and machine learning model. They do not independently establish the model's predictive accuracy.


## Application Screenshots

### Lower-Risk Prediction

![Lower-risk prediction](screenshots/lower-risk.png)

### Default-Risk Prediction

![Default-risk prediction](screenshots/default-risk.png)

### Application Health Check

![Application health check](screenshots/health-check.png)

### Interactive API Documentation

![Swagger API documentation](screenshots/api-documentation.png)

## Security Considerations

During application recovery and review, several modifications were implemented to improve the application:

- Filesystem path validation to restrict frontend file access to the intended web directory.
- Correction of API route ordering.
- Removal of unnecessary third-party debugging and analytics integrations.
- Preliminary review of recovered application files for exposed credentials.
- Restriction of the published container port to the local loopback interface.

These modifications represent preliminary security improvements and do not constitute a comprehensive security audit.

## Project Limitations

- The original model training code and dataset are not included in the recovered application.
- The frontend is distributed as bundled deployment assets rather than its original React development source.
- Some decorative frontend image assets were unavailable during application recovery.
- Model performance metrics have not been independently reproduced.
- The reconstructed application has been tested using Podman; native Docker execution has not been independently verified.
- The application is intended for local demonstration rather than production deployment.

## Future Improvements

- Recover or recreate the model training pipeline.
- Independently evaluate model accuracy, precision, recall, F1-score, and ROC-AUC.
- Implement model explainability techniques.
- Incorporate automated unit and integration testing.
- Implement model performance and data drift monitoring.
- Establish a CI/CD pipeline.
- Conduct a comprehensive application security assessment.
- Deploy the application to a cloud computing environment.

## Disclaimer

This project was developed for educational and technical demonstration purposes. Its predictions are screening estimates only and are not intended to be used for actual lending decisions, credit approval

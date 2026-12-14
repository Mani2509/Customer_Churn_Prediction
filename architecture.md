
# Customer Churn Prediction System
## System Architecture

```mermaid
flowchart TD
    A[Customer Input] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Input Validation]
    D --> E[ML Pipeline]
    E --> F[Preprocessing]
    F --> G[Logistic Regression Model]
    G --> H[Churn Probability]
    H --> I[Risk Classification]
    I --> J[Prediction Result]
    J --> B
    C --> K[Prediction Logs]

    L[EDA and Training Notebook] --> M[Trained Model]
    M --> E
```

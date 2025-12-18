```mermaid

flowchart TD
    A[Raw Data in S3] --> B[Bronze Layer]
    B --> C[Silver Layer Transformations]
    C --> D[Gold Layer Analytics]
    D --> E[Athena/Redshift/BI Tools]

```
# RecoMart - End-to-End Data Management Pipeline for Recommendation System

## Project Overview

RecoMart is an end-to-end data engineering and machine learning pipeline developed for building a scalable recommendation system. The project demonstrates the complete lifecycle of modern data management, from data ingestion to model training and evaluation.

The pipeline automates data collection, validation, preprocessing, feature engineering, feature storage, data versioning, recommendation model training, and evaluation.

This project was developed as part of the **Data Management for Machine Learning (AIMLCZG529 / DSECLZG529)** course.

---

# Business Problem

RecoMart is an e-commerce startup that wants to improve customer engagement by recommending products based on customer interactions and purchase history.

The platform receives data from multiple sources including:

- Customer Clickstream Logs
- Purchase History
- Product Catalog API (Fake Store API)

The objective is to continuously process incoming data and build a recommendation model that learns from fresh data.

---

# Objectives

- Automate data ingestion
- Validate incoming datasets
- Prepare clean datasets for analytics
- Engineer recommendation features
- Store reusable features
- Version datasets
- Train recommendation models
- Evaluate recommendation performance
- Build a reproducible ML pipeline

---

# Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Data Processing | Pandas |
| API Integration | Requests |
| Database | SQLite |
| Data Versioning | DVC |
| Model Tracking | MLflow |
| Recommendation Model | Surprise SVD |
| Version Control | Git |
| Visualization | Matplotlib |

---

# Data Sources

## 1. Purchase History

Source: CSV

Contains:

- Order ID
- User ID
- Product ID
- Quantity
- Price
- Purchase Timestamp

---

## 2. Clickstream Data

Source: CSV

Contains:

- User ID
- Product ID
- Event Type
- Timestamp

---

## 3. Product Metadata

Source:

https://fakestoreapi.com/products

Contains:

- Product Name
- Category
- Description
- Price
- Rating
- Rating Count

---

# Project Architecture

```

Purchase History CSV

Clickstream CSV

Fake Store API

│

▼

Data Ingestion

│

▼

Raw Data Storage

│

▼

Data Validation

│

▼

Data Preparation

│

▼

Feature Engineering

│

▼

Feature Store

│

▼

Data Versioning (DVC)

│

▼

Recommendation Model (SVD)

│

▼

MLflow Tracking

│

▼

Recommendation Output

```

---

# Folder Structure

```

recomart-pipeline/

│

├── config/

├── data/

│ ├── raw/

│ ├── processed/

│ └── model/

│

├── ingestion/

├── validation/

├── preprocessing/

├── transformation/

├── feature_store/

├── models/

├── orchestration/

├── database/

├── reports/

├── sql/

├── README.md

└── requirements.txt

```

---

# Pipeline Workflow

1. Data Ingestion
2. Raw Data Storage
3. Data Validation
4. Data Preparation
5. Feature Engineering
6. Feature Store
7. Data Versioning
8. Model Training
9. Model Evaluation

---

# Machine Learning Model

Algorithm:

Collaborative Filtering using Singular Value Decomposition (SVD)

Evaluation Metrics:

- RMSE
- Precision@10
- Recall@10
- NDCG@10

---

# Outputs

Generated datasets

- Raw Data
- Processed Dataset
- Feature Tables
- Training Dataset

Generated Models

- svd_model.pkl

Generated Database

- feature_store.db

Generated Reports

- Validation Report
- Model Metrics

---

# Future Improvements

- Real-time streaming using Kafka
- Cloud storage using AWS S3
- Snowflake Data Warehouse
- Feast Feature Store
- CI/CD using GitHub Actions
- Kubernetes Deployment

---

# Author

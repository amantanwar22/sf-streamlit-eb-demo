# Snowflake → Streamlit → AWS Elastic Beanstalk (Demo)

## Overview
This repository contains a Streamlit-based analytics UI designed to read data from Snowflake and run as a containerized application on AWS Elastic Beanstalk.

The goal of this work is to establish the flow:

Snowflake --> GitHub --> AWS, while also keeping all data inside Snowflake.

## Current Status
- Snowflake tables and schema definitions are version-controlled in GitHub
- Streamlit UI has been built and is fully functional using mock data
- Application is Dockerized (Python 3.10) and ready for cloud deployment
- Elastic Beanstalk deployment is still left

## What is left intentially (for now)
- Snowflake credentials and security configuration
- Live Snowflake queries from AWS
- IAM / Secrets Manager setup


## Architecture Summary
- Snowflake stores all customer and sales data
- GitHub stores application code and Snowflake table definitions
- AWS Elastic Beanstalk will host the Streamlit application

The Streamlit application will query Snowflake directly at runtime once connectivity is enabled.

## Next Steps
1. Deploy the Dockerized Streamlit app to AWS Elastic Beanstalk
2. Replace mock data with live Snowflake queries(API)
3. Add credential management for Snowflake connectivity
4. Improve dashboards and filters

## Notes
- No Snowflake data is stored in GitHub or AWS
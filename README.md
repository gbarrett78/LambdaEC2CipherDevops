# Lambda EC2 Auto-Shutdown

Automated EC2 instance shutdown using AWS Lambda, CloudFormation, and GitHub Actions CI/CD pipeline.

## Overview

This project deploys a Lambda function that automatically stops all running EC2 instances on a daily schedule. The infrastructure is defined using CloudFormation and deployed via GitHub Actions workflows to both Beta and Production environments.

**Key Features:**
- 🕐 Scheduled daily shutdown at 11 PM UTC (6 PM EST)
- 🔄 Automated CI/CD deployment with GitHub Actions
- 🏗️ Infrastructure as Code using CloudFormation
- 🔐 Secure credential management via GitHub Secrets
- 📊 CloudWatch logging for monitoring and verification

---

## Project Structure
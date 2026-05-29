# AI Government Scheme Eligibility Agent

## Project Overview

AI Government Scheme Eligibility Agent is an intelligent web application that helps citizens discover government schemes based on their personal profile and receive AI-powered guidance about eligibility, benefits, required documents, and application procedures.

The system combines rule-based eligibility checking with Large Language Model (LLM) capabilities to provide personalized assistance similar to a government helpdesk officer.

---

# Problem Statement

Many citizens are unaware of government schemes they qualify for. Common challenges include:

* Lack of awareness about available schemes
* Complex eligibility criteria
* Difficulty understanding application procedures
* Multiple schemes with different requirements

This AI Agent simplifies the process by automatically matching users with suitable schemes and answering their questions in natural language.

---

# Features

## Eligibility Detection

Users can provide details such as:

* Age
* Gender
* State
* Annual Income
* Student Status
* Farmer Status
* Employment Status
* Self-Employment Status
* BPL Status
* Disability Status

The system identifies schemes matching the user's profile.

---

## AI-Powered Scheme Assistant

Users can ask questions such as:

* What are the benefits?
* Am I eligible?
* What documents are required?
* What is the application process?
* What is the last date to apply?

The AI provides personalized and human-friendly responses.

---

## Conversational Interface

* Maintains conversation context
* Supports multiple follow-up questions
* Provides interactive guidance similar to a virtual assistant

---

# Why This Is an AI Agent

This project goes beyond a traditional chatbot.

## Traditional Chatbot

* Answers predefined questions
* No decision-making capability
* Limited personalization

## AI Agent

This system:

* Collects user information
* Evaluates eligibility
* Selects relevant schemes
* Understands user questions
* Generates personalized responses
* Maintains conversational context
* Acts as a virtual government advisor

---

# Technologies Used

| Component              | Technology    |
| ---------------------- | ------------- |
| Frontend               | Streamlit     |
| Backend                | Python        |
| AI Model               | Groq API      |
| LLM                    | Llama 3.1     |
| Data Storage           | JSON          |
| Environment Management | python-dotenv |

---

# Project Structure

```bash
AI-Government-Scheme-Eligibility-Agent/
│
├── app.py
├── eligibility.py
├── ai_assistant.py
├── schemes.json
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# How It Works

## Step 1

User enters personal details.

## Step 2

Eligibility engine evaluates scheme criteria.

## Step 3

Matching schemes are displayed.

## Step 4

User selects a scheme.

## Step 5

AI Assistant answers questions about the selected scheme.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/thrishak-crypto/AI-Government-Scheme-Eligibility-Agent-.git
```

## Navigate to Project Folder

```bash
cd AI-Government-Scheme-Eligibility-Agent-
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Streamlit App

```bash
streamlit run app.py
```

---

# Future Enhancements

## 1. Multi-Language Support

* English
* Hindi
* Kannada
* Telugu
* Tamil

## 2. Voice Assistant

Users can speak instead of typing.

## 3. PDF Application Guidance

Generate personalized application checklists.

## 4. Live Government API Integration

Fetch real-time scheme information.

## 5. Document Verification

Upload documents and verify eligibility automatically.

## 6. WhatsApp Integration

Access schemes through WhatsApp chatbot.

---

# Skills Demonstrated

* Python Development
* Streamlit
* AI Integration
* Prompt Engineering
* LLM Applications
* API Integration
* Session Management
* Rule-Based Systems
* Conversational AI
* Problem Solving

---

# Author

## Thrisha K

AI & Data Science Enthusiast

Project: **AI Government Scheme Eligibility Agent**

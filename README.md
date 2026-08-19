# FocusAI – AI Study Assistant

## Project Overview

**FocusAI – AI Study Assistant** is an AI-powered web application designed to help students understand and organize their study materials more effectively. The application combines Natural Language Processing (NLP), sentiment analysis, text generation, PDF processing, and text-to-speech functionality to provide an interactive study experience.

The system allows students to analyze study content, generate summaries and quizzes, understand difficult material through AI-generated explanations, identify the emotional sentiment of their input, and create personalized study plans based on their mood and available study time.

## Key Features

### 1. AI Study Material Explanation

Students can provide study material and receive an AI-generated explanation designed to make complex content easier to understand.

### 2. PDF Study Material Processing

Users can upload PDF documents. The application extracts text from the uploaded document and processes it for further analysis.

### 3. Automatic Summarization

The application uses a transformer-based NLP model to generate concise summaries from study content.

### 4. Quiz Generation

FocusAI automatically generates multiple-choice questions from provided study material. This allows students to test their understanding after studying.

### 5. Sentiment and Emotion Detection

The application analyzes the sentiment of user-provided text and identifies it as positive or negative. Based on the detected sentiment, the system provides supportive feedback and stores the user's current mood.

### 6. Key Point Extraction

Important sentences and keywords are extracted from processed study material to help students identify the main concepts.

### 7. Text-to-Speech

AI-generated explanations can be converted into speech using Google Text-to-Speech (gTTS), allowing students to listen to explanations instead of only reading them.

### 8. Mood-Based Study Planner

The study planner creates a day-wise study schedule from a list of topics and number of available days. The detected mood can influence the workload:

* Negative mood → lighter study workload
* Positive mood → increased study workload
* Neutral mood → standard workload

## Technologies Used

* **Python**
* **Flask**
* **Natural Language Processing (NLP)**
* **Hugging Face Transformers**
* **FLAN-T5 / GPT-2**
* **NLTK**
* **PyPDF2**
* **gTTS (Google Text-to-Speech)**
* **HTML**
* **CSS**
* **JavaScript**

## Project Structure

```text
AI_Study_Assistant/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── script.js
│   ├── style.css
│   ├── voice.mp3
│   └── image.jpg
│
└── README.md
```

## How It Works

The application follows a simple processing pipeline:

```text
User Input / PDF
       ↓
Text Extraction
       ↓
NLP Processing
       ↓
AI Model / Text Analysis
       ↓
Summary / Explanation / Quiz / Sentiment
       ↓
Personalized Study Support
```

For uploaded PDFs, PyPDF2 extracts the document text. NLTK is then used for sentence and word processing, while transformer-based models are used for AI-generated explanations and summaries. Sentiment analysis is performed using a pretrained transformer model.

## Objective

The primary objective of FocusAI is to create a single study assistant that combines multiple AI capabilities into one application instead of requiring students to use separate tools for summarization, explanation, quizzes, sentiment analysis, and study planning.

## Future Improvements

Potential future improvements include:

* More advanced personalized learning recommendations
* Improved question generation using context-aware NLP
* User authentication and persistent profiles
* Progress tracking and learning analytics
* More accurate emotion classification
* Integration of additional educational AI models
* Cloud deployment for public access
* Database integration for storing study history and plans

## Project Status

**Status:** Developed as an AI/ML academic project.

**Domain:** Artificial Intelligence / Machine Learning / Natural Language Processing

**Application Type:** AI-powered Web Application

# 🏆 Sports Quiz Agent

Sports Quiz Agent is an intelligent sports-based quiz application developed using Python, Streamlit and ChromaDB. The application dynamically generates quizzes from a sports knowledge base and supports multiple sports, difficulty levels and question formats while providing score analysis and performance feedback.

---

## Features

- Multiple Sports Support
    - Cricket
    - Football
    - Tennis
    - Olympics

- Multiple Difficulty Levels
    - Easy
    - Medium
    - Hard

- Dynamic Question Generation
    - MCQ Questions
    - True or False Questions
    - Fill in the Blank Questions

- Interactive Quiz Experience
    - User-friendly interface using Streamlit.
    - Randomized quiz generation.
    - Dynamic answer options.
    - Multiple question formats.

- Score Analysis
    - Total Score.
    - Percentage Calculation.
    - Performance Analysis.
    - Correct Answers Display.
    - Detailed Explanations.

- ChromaDB Integration
    - Stores sports facts efficiently.
    - Retrieves relevant sports information.
    - Supports semantic question retrieval.

- Session State Management
    - Prevents quiz resets.
    - Maintains selected answers.
    - Supports Play Again functionality.

---

## Technologies Used

| Technology | Purpose |
|-----------|---------|
| Python | Backend Development |
| Streamlit | User Interface |
| ChromaDB | Vector Database |
| JSON | Sports Knowledge Base |
| Git & GitHub | Version Control |

---

## Project Structure

```
sports-quiz-agent
│
├── app.py
│
├── data
│      sports_facts.json
│
├── src
│      generator.py
│      chroma_setup.py
│
├── chroma_db
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

## Sports Supported

- Cricket
- Football
- Tennis
- Olympics

Each sport contains questions categorized into:

- Easy
- Medium
- Hard

---

## Question Types

### MCQ

```
Who won the FIFA World Cup in 2022?

A) Argentina
B) Brazil
C) France
D) Germany
```

### True or False

```
TRUE OR FALSE

India won the ICC Cricket World Cup in 2011.
```

### Fill in the Blank

```
Fill in the Blank

The first Cricket World Cup was held in ________.
```

---

## Installation Guide

### Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Move into the Project Folder

```bash
cd Sports-Quiz-Agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / MacOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Setup ChromaDB

Run:

```bash
python src/chroma_setup.py
```

This will:

- Create the ChromaDB database.
- Store sports facts.
- Enable question retrieval.

---

## Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---

## Working of the Project

1. User selects:
    - Sport
    - Difficulty Level
    - Number of Questions

2. Quiz is generated dynamically.

3. Questions are displayed randomly.

4. User submits the quiz.

5. The application:
    - Calculates score.
    - Displays percentage.
    - Shows performance analysis.
    - Displays correct answers.
    - Provides explanations.

6. User can restart the quiz using Play Again.

---

## Performance Evaluation

The application evaluates users based on their scores.

| Percentage | Performance |
|-----------|-------------|
| 80% and Above | Excellent |
| 60% - 79% | Good |
| 40% - 59% | Average |
| Below 40% | Needs Improvement |

---

## Key Functionalities

- Dynamic Quiz Generation.
- Multiple Sports Support.
- Multiple Difficulty Levels.
- Randomized Questions.
- Score Calculation.
- ChromaDB Integration.
- Performance Analysis.
- Session State Management.
- Play Again Feature.
- Interactive User Interface.

---

## Future Enhancements

- AI-based Question Generation.
- Timer Based Quiz System.
- Leaderboard System.
- User Authentication.
- Cloud Deployment.
- Voice Assisted Quiz.
- Expanded Sports Dataset.

---

## Author

**Lokanath S**

Sports Quiz Agent was developed as part of a technical assignment to demonstrate:

- Python Programming
- Streamlit Development
- ChromaDB Integration
- Session State Management
- Dynamic Quiz Generation
- Problem Solving Skills
- Software Development Practices

---

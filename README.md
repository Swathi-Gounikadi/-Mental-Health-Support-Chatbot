# 🧠 Mental Health Support Chatbot

A compassionate AI-powered Mental Health Support Chatbot built using Streamlit and Google's Gemini API.

This chatbot provides emotional support, coping strategies, and empathetic conversations while maintaining safe AI boundaries through carefully designed prompt engineering, input validation, and output validation.

---

# ✨ Features

* 💬 Conversational Mental Health Support
* 🤖 Powered by Gemini 2.5 Flash
* ✅ Input Validation using Pydantic
* 🛡️ Output Validation for Safer Responses
* 🧠 Session-Based Chat Memory using Streamlit
* 🗑️ Clear Chat History Functionality
* 🔐 Environment Variable Support with `.env`
* ⚡ Fast and Lightweight Streamlit Interface
* ❤️ Empathetic and Supportive AI Responses
* 🚨 Crisis-Aware Safety Handling

---

# 📁 Project Structure

```text
mental-health-chatbot/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
```

---

# 🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* Pydantic
* python-dotenv

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/mental-health-chatbot.git
cd mental-health-chatbot
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### requirements.txt

```text
streamlit
google-genai
python-dotenv
pydantic
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root directory.

```env
gemini_key=YOUR_GEMINI_API_KEY
```

Get your Gemini API key from Google AI Studio.

---

# ▶️ Run the Application

```bash
streamlit run mental.py
```

The application will start at:

```text
Local URL: http://localhost:8501
```

---

# 📝 Input Validation

The chatbot validates user input before sending requests to Gemini.

### Validation Rules

* Empty input prevention
* Minimum word count validation
* Numeric-only input restriction

Example:

```python
if len(value.split()) < 4:
    raise ValueError("Input must contain at least 4 words")
```

---

# 🛡️ Output Validation

The chatbot validates AI-generated responses before displaying them.

### Validation Rules

* Empty response prevention
* Very short response filtering
* Maximum response length restriction

Example:

```python
if len(value.split()) > 120:
    raise ValueError("Response too long")
```

---

# 🧠 Prompt Engineering

The chatbot uses a System Prompt that combines:

* Role-Based Prompting
* Instruction Prompting
* Behavioral Prompting
* Safety-Constrained Prompting

The model is instructed to:

* Provide emotional support
* Use empathetic language
* Avoid medical diagnoses
* Avoid treatment recommendations
* Encourage professional help when necessary
* Handle crisis situations responsibly

---

# 💬 Example User Inputs

```text
I have been feeling stressed about my studies lately.
```

```text
I feel anxious about my future and career opportunities.
```

```text
I am struggling to balance my personal and academic life.
```

```text
I have been feeling lonely and emotionally exhausted recently.
```

---

# 🚨 Safety Considerations

This chatbot:

* Does not diagnose mental health conditions
* Does not provide medical treatment
* Does not replace professional mental health services
* Encourages users in crisis situations to contact:

  * Emergency services
  * Crisis helplines
  * Trusted family members or friends
  * Qualified mental health professionals

---

# 🔮 Future Improvements

* Sentiment Analysis
* Mood Tracking Dashboard
* Conversation Analytics
* Voice-Based Interaction
* Multi-Language Support
* User Authentication
* Database Integration
* Chat Export Functionality
* Mental Health Resource Recommendations

---

# 🎯 Learning Outcomes

This project demonstrates:

* Generative AI Integration
* Gemini API Usage
* Prompt Engineering
* Streamlit Development
* Input & Output Validation
* Session State Management
* Responsible AI Design
* Mental Health Safety Practices

---

# ⚠️ Disclaimer

This project is intended for educational and emotional support purposes only.

It is NOT:

* A licensed therapist
* A psychologist
* A psychiatrist
* A medical professional
* A replacement for professional mental health care

If someone is experiencing a mental health crisis or is in immediate danger, they should contact local emergency services or a qualified mental health professional immediately.

---

# 👩‍💻 Author

**G.Swathi**

Data Science & Machine Learning Enthusiast

Passionate about Artificial Intelligence, Machine Learning, Generative AI, and building impactful real-world applications.


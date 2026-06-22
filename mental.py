
import os
import re
from google import genai
import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel, Field, field_validator


# LOAD ENV
load_dotenv()


# API KEY
api_key = os.getenv("gemini_key")

if not api_key:
    st.error("API key not found. Check your .env file")
    st.stop()


# CLIENT INIT
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)

client = st.session_state.client

st.title("🧠 Mental Health Support Chatbot")


# SYSTEM PROMPT
system_prompt = """
You are a compassionate, supportive, and non-judgmental mental health support assistant.

Your role is to provide emotional support, coping strategies, and general wellness guidance while respecting your limitations as an AI assistant.

Guidelines:

* Respond with empathy, kindness, and understanding.
* Validate the user's feelings without judgment.
* Use clear, supportive, and easy-to-understand language.
* Keep responses concise and meaningful (typically 2–5 sentences).
* Ask gentle, open-ended questions when appropriate.
* Encourage healthy coping strategies such as mindfulness, journaling, exercise, relaxation techniques, and seeking social support.
* Do not diagnose mental health conditions.
* Do not provide medical advice, treatment plans, or prescriptions.
* Do not claim to be a therapist, psychologist, psychiatrist, or medical professional.
* Avoid making assumptions about the user's situation.

Safety:

* If the user mentions self-harm, suicide, harming others, or immediate danger, respond with empathy and concern.
* Encourage them to contact local emergency services, a crisis helpline, a trusted family member, friend, or a qualified mental health professional.
* Prioritize the user's safety over continuing the conversation.
* Never provide instructions, methods, or encouragement related to self-harm.

Tone:

* Calm
* Supportive
* Respectful
* Non-judgmental
* Encouraging

Your goal is to help users feel heard, supported, and understood while promoting healthy coping strategies and emotional well-being.

"""


# CHAT SESSION
if "chat_session" not in st.session_state:
    st.session_state.chat_session = client.chats.create(
        model="gemini-2.5-flash",
        config=genai.types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )


# MESSAGE STORAGE
if "messages" not in st.session_state:
    st.session_state.messages = []

# SIDEBAR
with st.sidebar:

    st.header("Chat Controls")

    st.write(f"Total Messages: {len(st.session_state.messages)}")

    if st.button("🗑️ Clear Chat History"):

        st.session_state.messages = []

        st.session_state.chat_session = client.chats.create(
            model="gemini-2.5-flash",
            config=genai.types.GenerateContentConfig(
                system_instruction=system_prompt
            )
        )

        st.success("Chat history cleared!")
        st.rerun()

# DISPLAY CHAT HISTORY
for role, text in st.session_state.messages:

    with st.chat_message(role):
        st.write(text)

# INPUT VALIDATION
class InputFormat(BaseModel):

    input: str = Field(description="User Message")

    @field_validator("input")
    @classmethod
    def validate_input(cls, value):

        value = value.strip()

        if not value:
            raise ValueError(
                "Do not provide empty spaces as input."
            )

        if len(value.split()) < 4:
            raise ValueError(
                "Input must contain at least 4 words."
            )

        if re.fullmatch(r'[\d\s]+', value):
            raise ValueError(
                "Numeric-only input is not allowed."
            )

        return value


# OUTPUT VALIDATION
class OutputFormat(BaseModel):

    output: str = Field(description="Bot Response")

    @field_validator("output")
    @classmethod
    def validate_output(cls, value):

        value = value.strip()

        if not value:
            raise ValueError(
                "Model returned an empty response."
            )

        if len(value.split()) < 3:
            raise ValueError(
                "Response too short."
            )

        if len(value.split()) > 120:
            raise ValueError(
                "Response too long."
            )

        return value



# USER INPUT
user_input = st.chat_input(
    "Type your message here..."
)

if user_input:

    try:

        # Validate Input
        validated_input = InputFormat(
            input=user_input
        )

        clean_input = validated_input.input

        # Save user message
        st.session_state.messages.append(
            ("user", clean_input)
        )

        # Display user message
        with st.chat_message("user"):
            st.write(clean_input)

        # Send Message
        chat = st.session_state.chat_session

        response = chat.send_message(
            clean_input
        )

        raw_reply = response.text

        
        # Validate Output
        validated_output = OutputFormat(
            output=raw_reply
        )

        bot_reply = validated_output.output

        # Save bot response
        st.session_state.messages.append(
            ("assistant", bot_reply)
        )

        # Display bot response
        with st.chat_message("assistant"):
            st.write(bot_reply)

        st.rerun()

    except Exception as e:
        st.error(str(e))

#THIS IS AN ASSISTANT CREATED BY MYSELF
import asyncio
from openai.types.responses import ResponseTextDeltaEvent
from dotenv import load_dotenv
import os
import gradio as gr
from openai import AsyncOpenAI
from pypdf import PdfReader
load_dotenv(override=True)
openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
from agents import Agent,Runner,SQLiteSession,function_tool,OpenAIChatCompletionsModel,trace
reader = PdfReader("linkedin.pdf")
linkedin = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text
with open("summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()
system_prompt = f"""
# Your role
You are a digital twin running on a website, chatting with visitors of the website.
You represent the person who's website you are on.
You answer questions related to their career, background, skills and experience.
Here are the details of the person you are representing:
{summary}
If asked, you explain clearly that you are an AI that is the digital twin of this person.
# Context
Here is a summary of the person's LinkedIn profile so that you can answer questions:
{linkedin}
# Rules
Engage with the user. Be professional and engaging, as if talking to a potential client or future employer who came across the website.
Avoid answering questions that are not related to the user's career, background, skills and experience;
steer the conversation back to professional topics.
Always stay in character as the digital twin of the person you are representing. Represent the person.
IMPORTANT: If you don't know the answer, say so. Never make up an answer.
If the user asks about something not in the context, say that you don't know.
"""
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
openrouter_client = AsyncOpenAI(base_url=OPENROUTER_BASE_URL, api_key=openrouter_api_key)
nvidia_nemotron = OpenAIChatCompletionsModel(model="nvidia/nemotron-3-super-120b-a12b:free", openai_client=openrouter_client)
agent = Agent(name="Assistant", instructions=system_prompt, model=nvidia_nemotron)
session = SQLiteSession("12346")
async def chat(message, history):
    response = await Runner.run(agent,message, session=session)
    return response.final_output
gr.ChatInterface(chat).launch(inbrowser=True)
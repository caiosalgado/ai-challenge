import os
from datetime import datetime
from dotenv import load_dotenv
import streamlit as st
from agent import build_agent

load_dotenv()

st.set_page_config(page_title="AI Market Chat Agent", page_icon="💬")
st.title("AI Market Chat Agent")

# Conversation state (no pre/post processing of text)
if "messages" not in st.session_state:
	st.session_state.messages = []  # list of {"role": "user"|"assistant", "content": str}

# Load style prompt (strict rules + few-shots)
STYLE_PROMPT_PATH = os.path.join("prompts", "system_style.txt")
STYLE_PROMPT = ""
try:
	with open(STYLE_PROMPT_PATH, "r", encoding="utf-8") as f:
		STYLE_PROMPT = f.read()
except FileNotFoundError:
	STYLE_PROMPT = ""

agent = build_agent(system_prompt=STYLE_PROMPT)

# Render history verbatim
for msg in st.session_state.messages:
	with st.chat_message(msg["role"]):
		st.markdown(msg["content"])

# Input
user_msg = st.chat_input("Ask about prices, history, % change, moving averages...")
if user_msg:
	# Append user message verbatim
	st.session_state.messages.append({"role": "user", "content": user_msg})

	with st.chat_message("assistant"):
		# Convert Streamlit message history to LangGraph format
		langraph_messages = []
		
		# Add date context to system
		today = datetime.now().strftime("%Y-%m-%d")
		langraph_messages.append(("system", f"Today is {today}. {STYLE_PROMPT}"))
		
		# Convert conversation history
		for msg in st.session_state.messages:
			role = "human" if msg["role"] == "user" else "ai"
			langraph_messages.append((role, msg["content"]))
		
		try:
			result = agent.invoke({"messages": langraph_messages})
			# Extract the final AI message from LangGraph response
			final_message = result["messages"][-1]
			answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
		except Exception as e:
			st.error(f"Debug: {type(e).__name__}: {e}")
			answer = "Sorry, I couldn't retrieve data now."
		# Append and display the model's text verbatim
		st.session_state.messages.append({"role": "assistant", "content": answer})
		st.markdown(answer)

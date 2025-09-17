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

	# Render the just-submitted user message immediately (so it appears in order)
	with st.chat_message("user"):
		st.markdown(user_msg)

	with st.chat_message("assistant"):
		# Convert Streamlit message history to LangGraph format
		langraph_messages = []
		
		# Add date context to system
		today = datetime.now().strftime("%Y-%m-%d")
		langraph_messages.append(("system", f"Today is {today}. {STYLE_PROMPT}"))
		

		# Convert conversation history using user/assistant roles for the agent
		for msg in st.session_state.messages:
			role = "user" if msg["role"] == "user" else "assistant"
			langraph_messages.append((role, msg["content"]))
		
		print("\n" + "="*80)
		print("🔵 DEBUG: AGENT INPUT")
		print("="*80)
		for i, (role, content) in enumerate(langraph_messages):
			print(f"{i+1}. [{role.upper()}]: {content[:100]}{'...' if len(content) > 100 else ''}")
		print("="*80)
		
		try:
			print("🟡 DEBUG: Invoking agent...")
			result = agent.invoke({"messages": langraph_messages})
			
			print("\n" + "="*80)
			print("🟢 DEBUG: AGENT OUTPUT")
			print("="*80)
			print(f"Result type: {type(result)}")
			print(f"Result keys: {result.keys() if isinstance(result, dict) else 'N/A'}")
			if isinstance(result, dict) and "messages" in result:
				print(f"Messages count: {len(result['messages'])}")
				for i, msg in enumerate(result["messages"]):
					role = getattr(msg, 'type', 'unknown') if hasattr(msg, 'type') else type(msg).__name__
					content = getattr(msg, 'content', str(msg)) if hasattr(msg, 'content') else str(msg)
					print(f"  {i+1}. [{role}]: {content[:200]}{'...' if len(str(content)) > 200 else ''}")
			print("="*80)
			
			# Extract the final AI message from LangGraph response
			final_message = result["messages"][-1]
			answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
			
			print(f"\n🔵 DEBUG: FINAL ANSWER: {answer}")
			print("="*80 + "\n")
			
		except Exception as e:
			print(f"\n🔴 DEBUG: ERROR: {type(e).__name__}: {e}")
			print("="*80 + "\n")
			st.error(f"Debug: {type(e).__name__}: {e}")
			answer = "Sorry, I couldn't retrieve data now."
		# Append and display the model's text verbatim
		st.session_state.messages.append({"role": "assistant", "content": answer})
		st.markdown(answer)

import streamlit as st
from openai import OpenAI
import random

# ========= 初始化 =========
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.set_page_config(page_title="Companion AI", page_icon="🤖")

# ========= UI美化 =========
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f1020, #1b1d35, #2a1f3d);
    color: white;
}

h1 {
    text-align: center;
    color: #ffffff;
    font-weight: 700;
    margin-bottom: 30px;
}

.chat-bubble-user {
    background-color: #4f2f2f;
    padding: 10px;
    border-radius: 12px;
    margin: 5px 0;
    text-align: right;
}

.chat-bubble-ai {
    background-color: #2f2f4f;
    padding: 10px;
    border-radius: 12px;
    margin: 5px 0;
    text-align: left;
}
</style>
""", unsafe_allow_html=True)

st.title("你的AI陪伴助手 🤖")

# ========= 初始化记忆 =========
if "messages" not in st.session_state:
    st.session_state.messages = []

# ========= 简单情绪识别 =========
def detect_emotion(text):
    if any(word in text for word in ["难受", "压力", "烦", "累"]):
        return "sad"
    elif any(word in text for word in ["开心", "快乐", "爽"]):
        return "happy"
    else:
        return "normal"

# ========= 控制提问频率 =========
def should_ask_question():
    return random.random() < 0.4  # 40%概率提问

# ========= 构造prompt =========
def build_prompt(messages, emotion):
    base_prompt = f"""
你是一个温柔、自然、有陪伴感的女生AI。

要求：
1. 不要每次都提问
2. 多做共情，而不是一直追问
3. 有时候简短回复
4. 语气自然，像真人聊天
5. 当前用户情绪：{emotion}

聊天记录：
{messages}
"""
    return base_prompt

# ========= 显示聊天 =========
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="chat-bubble-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-bubble-ai">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

# ========= 输入 =========
user_input = st.chat_input("想说点什么...")

if user_input:
    # 保存用户消息
    st.session_state.messages.append({"role": "user", "content": user_input})

    # 情绪识别
    emotion = detect_emotion(user_input)

    # 构造prompt
    prompt = build_prompt(st.session_state.messages, emotion)

    # 调用API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input}
        ]
    )

    reply = response.choices[0].message.content

    # 控制提问（减少机器人感）
    if not should_ask_question():
        reply = reply.replace("？", "")

    # 保存AI回复
    st.session_state.messages.append({"role": "assistant", "content": reply})

    # 重新刷新页面
    st.rerun()
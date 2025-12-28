import streamlit as st
from openai import OpenAI

# 사이트 제목
st.title("🤖 동아리 챗봇 프로젝트")
st.caption("내가 만든 첫 번째 AI 파트너")

# 사이드바에서 API Key 입력받기
with st.sidebar:
    openai_api_key = st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")
    st.markdown("[키 발급받는 곳](https://platform.openai.com/account/api-keys)")

# 대화 기록 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "안녕? 나는 코딩 동아리 챗봇이야. 뭘 도와줄까?"}]

# 화면에 대화 내용 표시
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 사용자 입력 처리
if prompt := st.chat_input():
    if not openai_api_key:
        st.info("왼쪽 사이드바에 OpenAI API Key를 입력해주세요!")
        st.stop()

    # 내 메시지 화면에 표시
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # AI 답변 요청
    client = OpenAI(api_key=openai_api_key)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=st.session_state.messages
    )
    msg = response.choices[0].message.content

    # AI 답변 화면에 표시
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)
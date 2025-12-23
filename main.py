import streamlit as st

# 페이지 설정
st.set_page_config(page_title="나의 감성 MBTI 찾기", page_icon="✨", layout="centered")

# CSS를 이용한 파스텔 톤 스타일링
st.markdown("""
    <style>
    .main {
        background-color: #fdfcf0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        border: 1px solid #ffcfdf;
        background-color: #ffffff;
        color: #555;
        padding: 10px;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #ffcfdf;
        color: white;
        border: 1px solid #ffcfdf;
    }
    .question-box {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 20px;
        border-left: 5px solid #d0e1ff;
    }
    h1 {
        color: #778899;
        text-align: center;
        font-family: 'Nanum Gothic', sans-serif;
    }
    .result-text {
        font-size: 24px;
        font-weight: bold;
        color: #ff8fab;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# 질문 데이터 (E/I, S/N, T/F, J/P 순서로 각 3문항씩 총 12문항)
questions = [
    {"q": "주말에 에너지를 얻는 방법은?", "a": "친구들과 시끌벅적하게 놀기", "b": "집에서 조용히 혼자만의 시간 갖기", "type": "EI"},
    {"q": "새로운 사람을 만났을 때 나는?", "a": "먼저 말을 걸며 분위기를 주도한다", "b": "상대방이 말을 걸 때까지 기다린다", "type": "EI"},
    {"q": "모임에서 나는 주로 어떤 편인가요?", "a": "분위기 메이커 역할", "b": "경청하고 호응하는 역할", "type": "EI"},
    
    {"q": "사과를 보면 드는 생각은?", "a": "빨갛고 맛있겠다, 아삭하겠지?", "b": "뉴턴의 사과? 백설공주? 스마트폰 로고?", "type": "SN"},
    {"q": "여행 계획을 세울 때 중요하게 생각하는 것은?", "a": "실제로 갈 수 있는 장소와 운영 시간 확인", "b": "그곳의 분위기와 느껴질 감동 상상하기", "type": "SN"},
    {"q": "설명서를 읽을 때 나의 태도는?", "a": "순서대로 꼼꼼히 읽고 따라한다", "b": "대충 훑어보고 직관적으로 시작한다", "type": "SN"},
    
    {"q": "친구가 속상한 일을 털어놓을 때 나의 반응은?", "a": "해결책을 고민하고 조언해준다", "b": "충분히 공감해주고 위로해준다", "type": "TF"},
    {"q": "더 가치 있다고 생각하는 사람은?", "a": "냉철한 판단력을 가진 사람", "b": "따뜻한 마음씨를 가진 사람", "type": "TF"},
    {"q": "비판을 들었을 때 나는?", "a": "내용의 논리적 타당성을 먼저 따진다", "b": "말하는 사람의 말투나 감정을 먼저 살핀다", "type": "TF"},
    
    {"q": "약속 장소로 향할 때 나의 모습은?", "a": "이미 정해진 시간과 장소에 맞춰 출발", "b": "그때그때 기분에 따라 유동적으로 움직임", "type": "JP"},
    {"q": "책상 위 상태는 보통 어떤가요?", "a": "필요한 것들이 정해진 자리에 깔끔하게 정리됨", "b": "자유분방하게 널려 있지만 나름의 질서가 있음", "type": "JP"},
    {"q": "과제를 할 때 나의 스타일은?", "a": "미리미리 계획을 세워 여유 있게 끝냄", "b": "마감 직전의 긴박함 속에서 집중력이 폭발함", "type": "JP"}
]

# 결과 데이터 및 테마 추천
mbti_results = {
    "ENFP": {"theme": "무지개 빛 비눗방울", "desc": "자유로운 영혼, 활발하고 창의적인 당신!"},
    "INFJ": {"theme": "안개 낀 새벽 숲", "desc": "깊은 통찰력과 따뜻한 마음을 가진 예술가적 기질."},
    "ESTJ": {"theme": "정돈된 화이트 데스크", "desc": "철저하고 체계적인 현실의 관리자."},
    "ISFP": {"theme": "해 질 녘 따뜻한 해변", "desc": "다정하고 온화하며 현재를 즐기는 예술가."},
    "ENTP": {"theme": "반짝이는 네온사인", "desc": "끊임없는 호기심과 논쟁을 즐기는 발명가."},
    "INTJ": {"theme": "깊은 밤의 서재", "desc": "전략적이고 독립적인 완벽주의자."},
    "ESFJ": {"theme": "포근한 애프터눈 티 세트", "desc": "친절하고 사교적인 협력자."},
    "ISTP": {"theme": "금속 재질의 워크숍", "desc": "냉철한 이성과 호기심을 가진 만능 재주꾼."},
    "ENFJ": {"theme": "햇살 가득한 광장", "desc": "정의로운 마음과 카리스마를 겸비한 리더."},
    "INFP": {"theme": "파스텔 톤 수채화화폭", "desc": "몽상가적 기질과 깊은 감수성을 지닌 영혼."},
    "ESTP": {"theme": "익스트림 스포츠 경기장", "desc": "현실적이고 활동적인 에너지의 소유자."},
    "ISTJ": {"theme": "클래식한 아날로그 시계", "desc": "신중하고 철저하며 책임감 있는 원칙주의자."},
    "ENTJ": {"theme": "구름 위 비행기 뷰", "desc": "비전을 제시하는 당당한 리더."},
    "INTP": {"theme": "우주의 성운", "desc": "논리적이고 분석적인 사색가."},
    "ESFP": {"theme": "화려한 페스티벌 무대", "desc": "인생을 축제처럼 즐기는 분위기 메이커."},
    "ISFJ": {"theme": "정갈한 코튼 침구", "desc": "차분하고 헌신적인 보호자."}
}

# 앱 상태 관리
if 'step' not in st.session_state:
    st.session_state.step = 0
    st.session_state.scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}

def main():
    st.markdown("<h1>✨ 파스텔 MBTI 테스트 ✨</h1>", unsafe_allow_html=True)
    
    if st.session_state.step < len(questions):
        # 질문 단계
        q_idx = st.session_state.step
        q_data = questions[q_idx]
        
        st.markdown(f"<div class='question-box'>", unsafe_allow_html=True)
        st.write(f"**Q{q_idx + 1}. {q_data['q']}**")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button(q_data['a']):
                update_score(q_data['type'][0])
        with col2:
            if st.button(q_data['b']):
                update_score(q_data['type'][1])
        st.markdown("</div>", unsafe_allow_html=True)
        
        # 진행률 바
        progress = (q_idx + 1) / len(questions)
        st.progress(progress)
        
    else:
        # 결과 계산
        res = ""
        s = st.session_state.scores
        res += "E" if s["E"] >= s["I"] else "I"
        res += "S" if s["S"] >= s["N"] else "N"
        res += "T" if s["T"] >= s["F"] else "F"
        res += "J" if s["J"] >= s["P"] else "P"
        
        result_info = mbti_results.get(res, {"theme": "심플 테마", "desc": "당신은 멋진 사람입니다!"})
        
        st.markdown("<div class='question-box'>", unsafe_allow_html=True)
        st.markdown(f"<p class='result-text'>당신의 결과는 '{res}' 입니다!</p>", unsafe_allow_html=True)
        st.write(f"**성격 요약:** {result_info['desc']}")
        st.write("---")
        st.write(f"🎨 **추천 이미지 테마:** {result_info['theme']}")
        st.info(f"'{result_info['theme']}' 테마의 배경화면이나 소품을 활용해 공간을 꾸며보시는 건 어떨까요?")
        
        if st.button("다시 테스트하기"):
            st.session_state.step = 0
            st.session_state.scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

def update_score(char):
    st.session_state.scores[char] += 1
    st.session_state.step += 1

if __name__ == "__main__":
    main()

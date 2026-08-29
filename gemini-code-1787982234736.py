import streamlit as st
import re

# 페이지 설정
st.set_page_config(page_title="서논술형 자동 채점 시스템", layout="wide")

st.title("📝 2회 시험 대비 서논술형 답안 자동 채점 시스템")
st.caption("제공된 채점 기준표 및 감점 가이드를 기반으로 한 로직 채점기입니다.")

# 세트 선택
selected_set = st.sidebar.selectbox("채점할 문항 세트를 선택하세요", ["세트 1: 사회적 촉진/억제", "세트 2: 정전기의 특징", "세트 3: AI와 예술"])

st.markdown("---")

# ==========================================
# SET 1 채점 로직
# ==========================================
if selected_set == "세트 1: 사회적 촉진/억제":
    st.header("📌 세트 1: 사회적 촉진과 사회적 억제")
    
    # [서논술형 1]
    st.subheader("[서·논술형 1] 표 요약 문항")
    col1, col2, col3 = st.columns(3)
    with col1:
        s1_1 = st.text_input("(1) 과제의 특성 답안:")
    with col2:
        s1_2 = st.text_input("(2) 효율적인 방법 답안:")
    with col3:
        s1_3 = st.text_input("(3) 관련 심리 현상 답안:")

    # [서논술형 2]
    st.subheader("[서·논술형 2] 설명문 작성 문항")
    st.caption("※ 각 문장 끝에 '(설명방법)'을 명시해야 합니다. (예: (예시), (대조))")
    s2_1 = st.text_area("(1) 문장 입력:")
    s2_2 = st.text_area("(2) 문장 입력:")

    # [서논술형 3]
    st.subheader("[서·논술형 3] 영상 기획안 문항")
    col_a, col_b = st.columns(2)
    with col_a:
        s3_v_plan = st.text_input("(1) 시각 요소(Ⓐ) 연출 계획:")
        s3_v_eff = st.text_area("(1) 시각 요소(Ⓐ) 연출 효과:")
    with col_b:
        s3_a_plan = st.text_input("(2) 청각 요소(Ⓑ) 연출 계획:")
        s3_a_eff = st.text_area("(2) 청각 요소(Ⓑ) 연출 효과:")

    if st.button("세트 1 답안 채점하기"):
        st.markdown("### 📊 채점 결과 리포트")
        score = 0
        
        # 1-1 채점
        st.write("#### [서·논술형 1] 결과")
        # (1)
        if any(k in s1_1 for k in ["쉬운", "친숙", "노력"]):
            st.success("(1) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(1) 오답/부분점수 감점: '쉬운', '친숙한', '노력이 적게 드는'의 의미가 포함되어야 합니다.")
        # (2)
        if "혼자" in s1_2 and any(k in s1_2 for k in ["집중", "차분", "공부"]):
            st.success("(2) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(2) 오답/부분점수 감점: '혼자'와 '집중/차분' 키워드가 필수입니다.")
        # (3)
        if s1_3.strip() == "사회적 억제":
            st.success("(3) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(3) 오답: 오직 '사회적 억제' 용어만 정답 인정됩니다.")

        # 1-2 채점
        st.write("#### [서·논술형 2] 결과")
        m1 = re.search(r'\(([^)]+)\)$', s2_1.strip())
        m2 = re.search(r'\(([^)]+)\)$', s2_2.strip())
        
        if not m1 or not m2:
            st.error("설명 방법 오류: 두 문장 모두 문장 끝에 '(설명방법)' 형식으로 작성해야 합니다.")
        else:
            method1, method2 = m1.group(1), m2.group(1)
            valid_methods = ["정의", "예시", "인과", "분석", "비교", "대조", "분류", "구분"]
            
            if method1 not in valid_methods or method2 not in valid_methods:
                st.error("설명 방법 오류: 1쪽에 명시된 공식 설명 방법 명칭을 사용해야 합니다.")
            elif method1 == method2:
                st.error(f"설명 방법 중복 감점: 서로 다른 설명 방법을 사용해야 합니다. (입력됨: {method1}, {method2})")
            else:
                st.success(f"설명 방법 조건 충족: (1) {method1}, (2) {method2} (+2점)")
                score += 2

        # 1-3 채점
        st.write("#### [서·논술형 3] 결과")
        # 시각
        if any(k in s3_v_plan for k in ["혼자", "방", "독서실", "독립"]):
            if any(k in s3_v_eff for k in ["집중", "효율", "차분"]):
                st.success("시각 요소(Ⓐ) 연출 및 효과 정답 인정 (+1.5점)")
                score += 1.5
            else:
                st.warning("시각 요소(Ⓐ): 연출은 적절하나 효과에 '집중/효율' 관련 지문 근거가 누락되었습니다.")
        else:
            st.error("시각 요소(Ⓐ): '혼자/독립된 공간' 연출 계획이 드러나지 않았습니다.")
            
        # 청각
        if any(k in s3_a_plan for k in ["조용", "소음", "잔잔", "고요", "없"]):
            if any(k in s3_a_eff for k in ["몰입", "안정", "자극", "집중"]):
                st.success("청각 요소(Ⓑ) 연출 및 효과 정답 인정 (+1.5점)")
                score += 1.5
            else:
                st.warning("청각 요소(Ⓑ): 연출은 적절하나 효과에 '몰입/자극 감소' 관련 지문 근거가 누락되었습니다.")
        else:
            st.error("청각 요소(Ⓑ): '조용함/고요함' 연출 계획이 드러나지 않았습니다.")

        st.metric("총점", f"{score} / 7.0 점")

# ==========================================
# SET 2 채점 로직
# ==========================================
elif selected_set == "세트 2: 정전기의 특징":
    st.header("📌 세트 2: 정전기의 특징")
    
    # [서논술형 1]
    st.subheader("[서·논술형 1] 표 요약 문항")
    col1, col2, col3 = st.columns(3)
    with col1:
        s1_1 = st.text_input("(1) 물의 상태 비유 답안:")
    with col2:
        s1_2 = st.text_input("(2) 전하의 상태 답안:")
    with col3:
        s1_3 = st.text_input("(3) 위험성 답안:")

    # [서논술형 2]
    st.subheader("[서·논술형 2] 설명문 작성 문항")
    s2_1 = st.text_area("(1) 문장 입력:")
    s2_2 = st.text_area("(2) 문장 입력:")

    # [서논술형 3]
    st.subheader("[서·논술형 3] 영상 기획안 문항")
    col_a, col_b = st.columns(2)
    with col_a:
        s3_v_plan = st.text_input("(1) 시각 요소(Ⓐ) 연출 계획:")
        s3_v_eff = st.text_area("(1) 시각 요소(Ⓐ) 연출 효과:")
    with col_b:
        s3_a_plan = st.text_input("(2) 청각 요소(Ⓑ) 연출 계획:")
        s3_a_eff = st.text_area("(2) 청각 요소(Ⓑ) 연출 효과:")

    if st.button("세트 2 답안 채점하기"):
        st.markdown("### 📊 채점 결과 리포트")
        score = 0
        
        # 2-1 채점
        st.write("#### [서·논술형 1] 결과")
        if "높은 곳" in s1_1 and "고여" in s1_1:
            st.success("(1) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(1) 오답: '높은 곳'과 '고여 있는 물' 키워드가 모두 들어가야 합니다.")
            
        if "전하" in s1_2 and any(k in s1_2 for k in ["이동하지", "머물", "정지"]):
            st.success("(2) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(2) 오답: '전하' 명시 및 '이동하지 않음/머물러 있음' 표현이 필요합니다.")
            
        if any(k in s1_3 for k in ["위험하지 않", "피해가 없"]):
            st.success("(3) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(3) 오답: '위험하지 않음' 또는 '피해가 없음'이 명시되어야 합니다.")

        # 2-2 채점
        st.write("#### [서·논술형 2] 결과")
        m1 = re.search(r'\(([^)]+)\)$', s2_1.strip())
        m2 = re.search(r'\(([^)]+)\)$', s2_2.strip())
        
        if not m1 or not m2:
            st.error("설명 방법 오류: 문장 끝 괄호 표기 규칙을 지켜주세요.")
        else:
            method1, method2 = m1.group(1), m2.group(1)
            if method1 == method2:
                st.error("설명 방법 중복 감점: 두 문장의 설명 방법이 서로 달라야 합니다.")
            else:
                st.success(f"설명 방법 조건 충족: ({method1}, {method2}) (+2점)")
                score += 2

        # 2-3 채점
        st.write("#### [서·논술형 3] 결과")
        if "고여" in s3_v_plan or "호수" in s3_v_plan or "높은" in s3_v_plan:
            if any(k in s3_v_eff for k in ["전하", "이동", "위험", "피해"]):
                st.success("시각 요소(Ⓐ) 연출 및 효과 정답 인정 (+1.5점)")
                score += 1.5
            else:
                st.warning("시각 요소(Ⓐ): 연출은 적절하나 효과에 '전하 이동 없음 / 위험하지 않음' 근거가 누락되었습니다.")
        else:
            st.error("시각 요소(Ⓐ): '고여 있는 물/높은 곳' 연출 계획이 부족합니다.")

        if any(k in s3_a_plan for k in ["고요", "바람", "침묵", "조용", "없"]):
            if any(k in s3_a_eff for k in ["정(靜)", "조용", "정지", "머물", "위험"]):
                st.success("청각 요소(Ⓑ) 연출 및 효과 정답 인정 (+1.5점)")
                score += 1.5
            else:
                st.warning("청각 요소(Ⓑ): 연출은 적절하나 효과에 한자 '정(靜)'의 의미나 '정지 상태' 지문 근거가 누락되었습니다.")
        else:
            st.error("청각 요소(Ⓑ): '고요함/소음 없음' 연출이 부족합니다.")

        st.metric("총점", f"{score} / 7.0 점")

# ==========================================
# SET 3 채점 로직
# ==========================================
elif selected_set == "세트 3: AI와 예술":
    st.header("📌 세트 3: 인공 지능이 그린 그림과 예술")
    
    # [서논술형 1]
    st.subheader("[서·논술형 1] 표 요약 문항")
    col1, col2, col3 = st.columns(3)
    with col1:
        s1_1 = st.text_input("(1) 올림픽 비유 답안:")
    with col2:
        s1_2 = st.text_input("(2) 예술 여부 및 근거 답안:")
    with col3:
        s1_3 = st.text_input("(3) 예술로서의 가치 답안:")

    # [서논술형 2]
    st.subheader("[서·논술형 2] 설명문 작성 문항")
    s2_1 = st.text_area("(1) 문장 입력:")
    s2_2 = st.text_area("(2) 문장 입력:")

    # [서논술형 3]
    st.subheader("[서·논술형 3] 영상 기획안 문항 (총 6점)")
    col_a, col_b = st.columns(2)
    with col_a:
        s3_v_plan = st.text_input("(1) 시각 요소(Ⓐ) 연출 계획:")
        s3_v_eff = st.text_area("(1) 시각 요소(Ⓐ) 연출 효과:")
    with col_b:
        s3_a_plan = st.text_input("(2) 청각 요소(Ⓑ) 연출 계획:")
        s3_a_eff = st.text_area("(2) 청각 요소(Ⓑ) 연출 효과:")

    if st.button("세트 3 답안 채점하기"):
        st.markdown("### 📊 채점 결과 리포트")
        score = 0
        
        # 3-1 채점
        st.write("#### [서·논술형 1] 결과")
        if "로봇" in s1_1 and "피겨" in s1_1:
            st.success("(1) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(1) 오답: 지문의 '로봇의 (실수 없는) 피겨 스케이팅' 비유가 들어가야 합니다.")
            
        if any(k in s1_2 for k in ["감정", "철학", "이야기", "경험"]) and any(k in s1_2 for k in ["어렵다", "아니다", "없다"]):
            st.success("(2) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(2) 오답: 감정/철학/이야기가 '없다'는 판단 근거가 포함되어야 정답 처리됩니다.")
            
        if any(k in s1_3 for k in ["변화", "범주", "확장", "상징"]):
            st.success("(3) 정답입니다. (+1점)")
            score += 1
        else:
            st.error("(3) 오답: '미술계 변화', '범주 확장', '상징적 가치' 중 하나 이상 명시되어야 합니다.")

        # 3-2 채점
        st.write("#### [서·논술형 2] 결과")
        m1 = re.search(r'\(([^)]+)\)$', s2_1.strip())
        m2 = re.search(r'\(([^)]+)\)$', s2_2.strip())
        
        if not m1 or not m2:
            st.error("설명 방법 오류: 문장 끝 괄호 표기를 확인해 주세요.")
        else:
            method1, method2 = m1.group(1), m2.group(1)
            if method1 == method2:
                st.error("설명 방법 중복 감점: 서로 다른 설명 방법을 활용해야 합니다.")
            else:
                st.success(f"설명 방법 조건 충족: ({method1}, {method2}) (+2점)")
                score += 2

        # 3-3 채점 (배점 6점)
        st.write("#### [서·논술형 3] 결과")
        if any(k in s3_v_plan for k in ["선수", "작가", "고뇌", "열정", "땀", "노력"]):
            if any(k in s3_v_eff for k in ["감정", "철학", "경험", "관점", "울림", "감동"]):
                st.success("시각 요소(Ⓐ) 연출 및 효과 정답 인정 (+3.0점)")
                score += 3.0
            else:
                st.warning("시각 요소(Ⓐ): 연출은 적절하나 효과 서술 시 '작가의 감정/철학/삶의 경험/마음의 울림' 근거가 누락되었습니다.")
        else:
            st.error("시각 요소(Ⓐ): '인간 작가/선수의 노력 및 열정' 연출이 부족합니다.")

        if any(k in s3_a_plan for k in ["숨소리", "호흡", "음악", "오케스트라", "풍부"]):
            if any(k in s3_a_eff for k in ["대비", "열정", "감정", "울림"]):
                st.success("청각 요소(Ⓑ) 연출 및 효과 정답 인정 (+3.0점)")
                score += 3.0
            else:
                st.warning("청각 요소(Ⓑ): 연출은 적절하나 효과 서술 시 장면 1과의 '대비' 및 '인간의 감정/열정 전달' 근거가 누락되었습니다.")
        else:
            st.error("청각 요소(Ⓑ): '감정이 담긴 음악/소리' 연출이 부족합니다.")

        st.metric("총점", f"{score} / 11.0 점")
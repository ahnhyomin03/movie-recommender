"""가상 한국영화 추천 비교 웹서비스 (TF-IDF · Word2Vec · Sentence-BERT)"""
import os
import pandas as pd
import streamlit as st

BASE = os.path.dirname(os.path.abspath(__file__))
st.set_page_config(page_title="영화 추천 모델 비교", page_icon="🎬", layout="wide")


@st.cache_data
def load():
    rec = pd.read_csv(os.path.join(BASE, "recommendations.csv"))
    mv = pd.read_csv(os.path.join(BASE, "movies.csv"))
    return rec, mv


rec, mv = load()
models = list(dict.fromkeys(rec["모델"]))

st.title("🎬 가상 한국영화 추천 모델 비교")
st.caption("좋아하는 영화를 고르면 세 가지 추천 모델이 각각 고른 비슷한 영화 5편을 나란히 보여줍니다.")

title = st.selectbox("영화 제목 (입력해서 검색)", mv["title"].tolist(), index=0)
info = mv[mv["title"] == title].iloc[0]
st.markdown(f"**장르** {info['genre_text']}  ·  **키워드** {info['keyword_text']}  ·  "
            f"**개봉** {int(info['year'])}  ·  **평점** {info['vote_average']}")
with st.expander("줄거리 보기"):
    st.write(info["overview"])

cols = st.columns(len(models))
sub = rec[rec["검색영화"] == title]
for col, m in zip(cols, models):
    with col:
        st.subheader(m)
        t = sub[sub["모델"] == m][["순위", "추천영화", "장르", "유사도"]].copy()
        t["유사도"] = t["유사도"].map(lambda v: f"{v:.3f}")
        st.dataframe(t, hide_index=True, width="stretch")

same = set.intersection(*[set(sub[sub["모델"] == m]["추천영화"]) for m in models])
st.info(f"모든 모델이 공통으로 추천한 영화: {', '.join(sorted(same)) if same else '없음'}")
st.caption("빅데이터분석 과제1 · 제주대학교 경영정보학과")

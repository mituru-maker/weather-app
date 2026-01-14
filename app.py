import streamlit as st

st.set_page_config(page_title="お出かけアドバイザー", page_icon="☀️")

st.title("☀️ お天気・お出かけアドバイザー")
st.write("今日の予定に合わせて、最適な持ち物をアドバイスします。")

# 1. ユーザーに今の状況を選んでもらう
col1, col2 = st.columns(2)

with col1:
    weather = st.selectbox(
        "今日のお天気は？",
        ["晴れ", "くもり", "雨", "雪"]
    )

with col2:
    temp = st.slider("予想気温（度）", min_value=-10, max_value=40, value=20)

# 2. アドバイスのロジック（条件分岐）
st.divider()
st.subheader("🎒 おすすめの持ち物")

advice = []
icon = "✨"

# 天気による判定
if weather == "雨":
    advice.append("・折りたたみ傘（必須！）")
    advice.append("・タオル")
    icon = "☔"
elif weather == "雪":
    advice.append("・滑りにくい靴")
    advice.append("・カイロ")
    icon = "❄️"
elif weather == "晴れ":
    advice.append("・サングラス")
    advice.append("・日焼け止め")
    icon = "😎"

# 気温による判定
if temp <= 10:
    advice.append("・厚手のコート")
    advice.append("・マフラー")
elif temp >= 28:
    advice.append("・飲み物（熱中症注意！）")
    advice.append("・ハンディ扇風機")
else:
    advice.append("・薄手の羽織もの（調整しやすく）")

# 3. 結果の表示
st.success(f"今日の診断結果 {icon}")
for item in advice:
    st.write(item)

# おまけ機能：お出かけ準備完了ボタン
if st.button("準備完了！いってきます"):
    st.balloons()
if st.button("準備完了！いってきます"):
    st.balloons()
    # st.confetti()  ←ここを消すか、#をつければOK！
import streamlit as st

# 1. ページの設定とCSSデザイン（見た目を整える）
st.set_page_config(page_title="お出かけアドバイザーPro", page_icon="🌈")

# CSSを直接書き込んでデザインをカスタマイズ
st.markdown("""
    <style>
    /* 全体の背景を空のようなグラデーションに */
    .stApp {
        background: linear-gradient(to bottom, #e3f2fd, #ffffff);
    }
    /* タイトルのスタイル */
    h1 {
        color: #1565c0;
        text-align: center;
        text-shadow: 1px 1px 2px #bbdefb;
    }
    /* カード（アドバイス欄）の枠線 */
    .advice-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* 目的地のサジェスチョン機能 */
    .place-suggestion {
        background-color: #f5f5f5;
        padding: 5px;
        border-radius: 5px;
        margin-top: 5px;
    }
    
    /* アドバイスをもっとわかりやすくするためのカテゴリ分け */
    .indoor-category {
        background-color: #f5f5f5;
        padding: 5px;
        border-radius: 5px;
        margin-top: 5px;
    }
    
    .outdoor-category {
        background-color: #f5f5f5;
        padding: 5px;
        border-radius: 5px;
        margin-top: 5px;
    }
    
    .shopping-category {
        background-color: #f5f5f5;
        padding: 5px;
        border-radius: 5px;
        margin-top: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🌈 お出かけアドバイザー Pro")
st.write("天候、気温、そして**目的地**に合わせて最適な準備を提案します。")

# 2. ユーザー入力エリア
col1, col2 = st.columns(2)

with col1:
    weather = st.selectbox(
        "今日のお天気は？",
        ["晴れ", "くもり", "雨", "雪"]
    )
    # 【新機能】行き先の選択
    place = st.radio(
        "どこへ行きますか？",
        ["オフィス・学校", "公園・アウトドア", "カフェ・買い物"]
    )

with col2:
    temp = st.slider("予想気温（度）", min_value=-10, max_value=40, value=20)

# 3. アドバイスのロジック
st.divider()
st.subheader("🎒 あなたへの持ち物リスト")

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
    advice.append("・日傘や帽子")
    icon = "☀️"

# 気温による判定
if temp <= 10:
    advice.append("・厚手のコートやマフラー")
elif temp >= 28:
    advice.append("・飲み物（水分補給を！）")
    advice.append("・ハンディ扇風機")
else:
    advice.append("・調整しやすい薄手の羽織もの")

# 【新機能】場所による判定
if place == "公園・アウトドア":
    advice.append("・レジャーシート")
    advice.append("・虫除けスプレー")
elif place == "カフェ・買い物":
    advice.append("・エコバッグ")
    advice.append("・モバイルバッテリー")

# 4. 結果の表示
st.success(f"今日の診断結果 {icon}")

# アドバイスを箇条書きで表示
for item in advice:
    st.write(item)

st.divider()

# 5. 仕上げのボタン
if st.button("準備完了！いってきます"):
    st.balloons()
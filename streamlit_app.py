import streamlit as st
import random
#https://github.com/mina-Yi/guess-number-app.git
# 初始化答案
if 'secret_num' not in st.session_state:
    st.session_state.secret_num = random.randint(1, 100)
    st.session_state.guesses = 0

st.title("🎮 猜数字游戏")
st.write("我已经想好了一个 1～100 之间的数字，来猜猜看吧！")

# 输入框
guess = st.number_input("输入你的猜测：", min_value=1, max_value=100, step=1)

if st.button("提交答案"):
    st.session_state.guesses += 1

    if guess < st.session_state.secret_num:
        st.warning("小了一点，再大一点！")
    elif guess > st.session_state.secret_num:
        st.warning("大了一点，再小一点！")
    else:
        st.success(f"🎉 恭喜你猜对了！答案就是 {st.session_state.secret_num}")
        st.info(f"你一共猜了 {st.session_state.guesses} 次")
        
        # 重置游戏
        if st.button("再玩一次"):
            st.session_state.secret_num = random.randint(1, 100)
            st.session_state.guesses = 0
            st.rerun()

import streamlit as st
import datetime

# 页面设置
st.set_page_config(
    page_title="个人健康计划",
    page_icon="💪",
    layout="centered"
)

# 标题
st.title("💖 个人健康管理计划")
st.markdown("---")

# 1. 基本信息
st.subheader("📝 个人信息")
col1, col2 = st.columns(2)
with col1:
    height = st.number_input("身高 (cm)", min_value=100, max_value=220, value=170)
with col2:
    weight = st.number_input("体重 (kg)", min_value=30, max_value=200, value=65)

# BMI计算
if height > 0:
    bmi = weight / ((height / 100) ** 2)
    st.info(f"📊 你的BMI指数：**{bmi:.1f}**")

    if bmi < 18.5:
        st.warning("体型偏瘦，注意补充营养～")
    elif 18.5 <= bmi < 24:
        st.success("体型标准，继续保持！")
    elif 24 <= bmi < 28:
        st.warning("轻微超重，适当运动哦～")
    else:
        st.error("体型偏胖，建议健康饮食+运动")

st.markdown("---")

# 2. 每日健康计划
st.subheader("📅 今日健康计划")

# 饮食计划
st.markdown("### 🍚 饮食建议")
diet = {
    "早餐": "鸡蛋 + 牛奶 + 全麦面包",
    "午餐": "瘦肉/鱼 + 蔬菜 + 杂粮饭",
    "晚餐": "清淡蔬菜 + 少量主食",
    "饮水": "每天 1500-2000ml 温水"
}
for key, value in diet.items():
    st.markdown(f"- **{key}**：{value}")

# 运动计划
st.markdown("### 🏃 运动计划")
exercise = st.multiselect(
    "选择今天要做的运动",
    ["慢跑", "跳绳", "瑜伽", "力量训练", "散步", "篮球"]
)
if exercise:
    st.success(f"已选择运动：{', '.join(exercise)}")

st.markdown("### 😴 睡眠建议")
st.markdown("- 每晚睡眠 **7-8 小时**")
st.markdown("- 23:00 前入睡最佳")
st.markdown("- 睡前少看手机")

st.markdown("---")

# 3. 今日打卡
st.subheader("✅ 健康打卡")
if st.button("今天完成健康计划！"):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    st.success(f"🎉 打卡成功！时间：{now}")
    st.balloons()
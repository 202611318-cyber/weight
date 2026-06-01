import streamlit as st
import pandas as pd
import joblib

rf_model = joblib.load("weight_model_male.pkl")
st.title("몸무게 예측기")

# 사용자 입력
height = st.number_input("키(cm)", min_value=100.0, max_value=250.0, value=170.0)
waist = st.number_input("허리둘레(cm)", min_value=40.0, max_value=200.0, value=80.0)
hip = st.number_input("엉덩이둘레(cm)", min_value=50.0, max_value=200.0, value=95.0)
feet = st.number_input("발크기(cm)", min_value=15.0, max_value=40.0, value=26.0)
chest = st.number_input("가슴둘레(cm)", min_value=50.0, max_value=200.0, value=95.0)

# 예측 버튼
if st.button("몸무게 예측"):
    # DataFrame 생성
    input_data = pd.DataFrame(
        [[height, waist, hip, feet, chest]],
        columns=['키', '허리둘레', '엉덩이둘레', '발크기', '가슴둘레']
    )

    # 예측
    predicted_weight = rf_model.predict(input_data)

    # 결과 출력
    st.success(f"예측 몸무게: {predicted_weight[0]:.1f} kg")
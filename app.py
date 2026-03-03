import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="AI Running Predictor", page_icon="🏃‍♂️", layout="wide")
st.title("AI Running Performance Predictor")
st.write("This app can predict your running Pace based from Distance, Avg HR, and Elevation.")

@st.cache_resource
def train_model():
    df = pd.read_csv('data/raw-data-cleaned.csv')
    df['Gender_Num'] = df['Gender'].map({'M': 0, 'F': 1})
    df['Gender_Num'] = df['Gender_Num'].fillna(0)

    x = df[['Distance (KM)', 'Avg HR', 'Elevation (M)', 'Gender_Num']]
    y = df['Pace (Min/KM)']

    model = RandomForestRegressor(n_estimators=100, random_state=0)
    model.fit(x, y)
    return model

model = train_model()
tab1, tab2 = st.tabs(["Running Prediction", "Anyaltics and graphic"])

with tab1:
    st.header("Running Target Simulator")
    st.write(
        "Experiment with the metrics below to discover your optimal training formula. "
        "By adjusting variables like **Heart Rate** and route **Elevation**, you can simulate different running scenarios. "
        "Let's find the exact combination of physical effort and terrain needed to help you crush your running PR"
    )

    col1, col2, = st.columns(2)
    with col1:
        gender_input = st.selectbox("Your Gender", ["Male", "Female"])
        HR_inpur = st.slider("Avg Heart Rate (BPM)", min_value=100, max_value=200, value=155)
    with col2:
        distance_input = st.number_input("Targeted distance (KM)", min_value=1.0, max_value=200.0, value=5.0, step=0.5)
        elevation_input = st.number_input("Elevation Gain (Meter)", min_value=0, max_value=3000, value=15)

    if st.button("Predict your running Pace"):
        if gender_input == "Male":
            gender_num = 0
        else:
            gender_num = 1
        data = [[distance_input, HR_inpur, elevation_input, gender_num]]

        pace_predict = model.predict(data)[0]
        est_time = pace_predict * distance_input

        res_col1, res_col2 = st.columns(2)
        res_col1.metric("Average running pace", f"{pace_predict:.2f} Min/KM")
        res_col2.metric("Estimated finish time", f"{est_time:.2f} Minute")

with tab2:
    st.header("Running Data Analysis (EDA)")
    st.write("Below are the key insights and patterns discovered from analyzing tens of thousands of historical running records.")

    st.subheader("1. Correlation Heatmap")
    st.image("Visualization/Heatmap.png",
             caption="Correlation between running metrics. Darker blue indicates a stronger inverse correlation (e.g., lower Pace = higher HR).",
             use_container_width=True)
    st.write("Pay close attention to the intersection between **Pace (Min/KM)** and **Avg HR (Heart Rate)**. "
             "The value is negative (represented by the dark blue color). This indicates a strong inverse correlation: "
             "the lower the Pace value (meaning the runner is moving faster), the higher their heart rate climbs. "
             "This physiological response perfectly aligns with medical expectations, confirming that our dataset is "
             "highly reliable, robust, and well-suited for training our Machine Learning models!")
    st.markdown("---")

    st.subheader("2. Pace vs. Heart Rate")
    st.image("Visualization/Scatterplot.png",
             caption="Runner data distribution. A clear trend emerges: running at faster speeds (lower pace) demands a significantly higher heart rate.",
             use_container_width=True)
    st.write("The scatterplot clearly displays an upward trend moving towards the top-left of the chart. "
             "As runners push their pace toward the elite range of 3 to 4 minutes/km, the majority experience "
             "a spike in their average heart rate, frequently pushing past 160 BPM. Furthermore, the color-coding "
             "reveals that both male (blue dots) and female (orange dots) runners exhibit very similar physiological "
             "trends under physical stress, reinforcing the consistency of the data across genders.")
    st.markdown("---")

    st.subheader("3. Running Distance Distribution")
    st.image("Visualization/Boxplot.png",
             caption="The interquartile range shows most runners cover a distance between 5 and 12 KM per session.",
             use_container_width=True)
    st.write("Looking at the main boxes, the vast majority of running sessions for both men and women fall "
             "within the **5 KM to 12 KM** range. This represents the standard training distance for the average user. "
             "However, you will notice a dense cluster of 'outliers' (the dots extending above the top whisker). "
             "These represent long-distance sessions, indicating that a highly dedicated segment of our user base "
             "frequently tackles distances equivalent to a Half-Marathon (21.1 KM) or even further.")
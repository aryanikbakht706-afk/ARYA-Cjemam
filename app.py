import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import json
import hashlib
import joblib
import os
from io import BytesIO
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.tree import DecisionTreeRegressor
st.set_page_config(page_title="AI Startup SaaS", layout="wide")
plans = {
    "Free": 5,
    "Pro": 100,
    "Enterprise": -1
}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ======================
# 🗄 DATABASE
# ======================
conn = sqlite3.connect("saas.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    target TEXT,
    features TEXT,
    model TEXT,
    score REAL,
    mae REAL
)
""")

conn.commit()

# ======================
# 🔐 SESSION FIX
# ======================
if "user" not in st.session_state:
    st.session_state.user = None
    if "model_history" not in st.session_state:
        st.session_state.model_history = []
# ======================
# 🔐 AUTH (FIXED + RERUN)
# ======================
def auth():
    st.title("🔐 Startup SaaS Login")

    mode = st.radio("Mode", ["Login", "Sign Up"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Submit"):

        hashed = hash_password(password)

        if mode == "Sign Up":
            try:
                c.execute("INSERT INTO users VALUES (?, ?)", (username, hashed))
                conn.commit()
                st.success("Account created 🚀")
            except:
                st.error("User exists")

        else:
            c.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, hashed)
            )
            user = c.fetchone()

            if user:
                st.session_state.user = username
                st.success("Login OK 🚀")
                st.rerun()   # 🔥 FIX مهم
            else:
                st.error("Wrong credentials")

# ======================
# LOGIN CHECK
# ======================
if st.session_state.user is None:
    auth()
    st.stop()

# ======================
# 📊 APP
# ======================
st.title(f"🚀 AI Startup Dashboard - {st.session_state.user}")
st.sidebar.metric(
    "Models Trained",
    len(st.session_state.model_history)
)
file = st.file_uploader("Upload Excel file", type=["xlsx"])

if file:

    df = pd.read_excel(file)

    st.info("Processing data...")


    # فقط ستون‌های عددی را نگه دار
    numeric_cols = df.select_dtypes(include='number').columns.tolist()

    if len(numeric_cols) < 2:
        st.error("Excel file must contain at least 2 numeric columns.")
        st.stop()

    df = df[numeric_cols].copy()

    # حذف ردیف‌های ناقص
    df = df.dropna()

    # بررسی تعداد داده‌ها
    if len(df) < 5:
        st.error(
            f"Not enough rows after cleaning. Current rows: {len(df)}"
        )
        st.stop()

    st.success(f"Loaded {len(df)} rows successfully.")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📊 Data",
        "📈 Charts",
        "🤖 AI Engine",
        "📚 History",
        "🧠 Insights"
    ]
)
    # ======================
    # TAB 1
    # ======================
    with tab1:
        st.subheader("Dataset Preview")
        st.dataframe(df.head(50))

    # ======================
    # TAB 2
    # ======================
    with tab2:
        if len(numeric_cols) > 0:
            col = st.selectbox("Column", numeric_cols)

            st.plotly_chart(px.line(df, y=col))
            st.plotly_chart(px.bar(df, y=col))

    # ======================
    # TAB 3 - AI ENGINE
    # ======================
    with tab3:

        if len(numeric_cols) >= 2:

            target = st.selectbox("🎯 Target", numeric_cols)
            features = [c for c in numeric_cols if c != target]

            X = df[features]
            y = df[target]

            with st.spinner("Training AI models... 🤖"):

                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.2, random_state=42
                )

                models = {
                    "LinearRegression": LinearRegression(),
                    "RandomForest": RandomForestRegressor(
                        n_estimators=100,
                        random_state=42
                    ),
                    "DecisionTree": DecisionTreeRegressor(
                        random_state=42
                    )
}

                best_model = None
                best_score = -999
                best_name = ""
                results = []
                for name, model in models.items():
                    model.fit(X_train, y_train)
                    score = model.score(X_test, y_test)
                    results.append({
                        "Model": name,
                        "Score": score
                    })

                    if score > best_score:
                        best_score = score
                        best_model = model
                        best_name = name

                y_pred = best_model.predict(X_test)
                prediction_df = pd.DataFrame({
                    "Actual": y_test,
                    "Prediction": y_pred
                })
                leaderboard = pd.DataFrame(results)

                leaderboard = leaderboard.sort_values(
                    "Score",
                    ascending=False
                )

                st.subheader("🏆 Model Leaderboard")
                st.dataframe(leaderboard)
                prediction_df = pd.DataFrame({
                    "Actual": y_test.values,
                    "Prediction": y_pred
                })
            mae = mean_absolute_error(y_test, y_pred)
            csv = prediction_df.to_csv(index=False)

            st.download_button(
                "⬇️ Download Predictions",
                csv,
                file_name="predictions.csv",
                mime="text/csv"
            )
            st.success(f"Best Model: {best_name}")
            st.session_state.model_history.append({
                "Model": best_name,
                "Score": round(best_score, 4)
            })
            col1, col2, col3 = st.columns(3)
            col1.metric("R² Score", round(best_score, 3))
            col2.metric("MAE", round(mae, 3))
            col3.metric("Data Size", len(df))

            result_df = pd.DataFrame({
                "Actual": y_test.values,
                "Predicted": y_pred
            })

            st.line_chart(result_df)
            fig, ax = plt.subplots()

            ax.plot(
                prediction_df["Actual"].values,
                label="Actual"
            )

            ax.plot(
                prediction_df["Prediction"].values,
                label="Prediction"
            )

            ax.legend()

            st.pyplot(fig)
            # ======================
            # 💾 SAVE MODEL
            # ======================
            model_path = f"{st.session_state.user}_model.pkl"
            os.makedirs("models", exist_ok=True)
            joblib.dump(
                best_model,
                f"models/{st.session_state.user}_{best_name}.pkl"
            )
   
            # ======================
            # 💾 HISTORY
            # ======================
            c.execute("""
                INSERT INTO history (username, target, features, model, score, mae)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                st.session_state.user,
                target,
                json.dumps(features),
                best_name,
                float(best_score),
                float(mae)
            ))

            conn.commit()

            # ======================
            # 🔮 PREDICTION FIX
            # ======================
            st.subheader("🔮 Live Prediction")

            input_values = []

            for f in features:
                val = st.number_input(f"{f}", value=0.0)
                input_values.append(val)

            if st.button("Predict"):
                input_df = pd.DataFrame([input_values], columns=features)
                pred = best_model.predict(input_df)
                st.success(f"Prediction: {pred[0]}")

    # ======================
    # TAB 4
    # ======================
    with tab4:

        st.subheader("📚 Your History")

        data = pd.read_sql_query(
            "SELECT * FROM history WHERE username=?",
            conn,
            params=(st.session_state.user,)
        )

        st.dataframe(data)
        st.subheader("🏆 Session Models")
        st.dataframe(
            pd.DataFrame(
                st.session_state.model_history
            )
        )
    with tab5:

        st.subheader("🧠 Dataset Insights")

        st.write("Rows:", len(df))
        st.write("Columns:", len(df.columns))

        st.subheader("Statistics")
        st.dataframe(df.describe())

        st.subheader("Missing Values")

        missing = df.isnull().sum()

        st.dataframe(
            pd.DataFrame({
                "Column": missing.index,
                "Missing": missing.values
            })
        )

        st.subheader("Correlation Matrix")

        corr = df.corr(numeric_only=True)

        st.dataframe(corr)
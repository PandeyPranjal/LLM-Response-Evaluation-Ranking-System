import streamlit as st
import pandas as pd
from evaluator import evaluate_response

st.set_page_config(page_title="AI Response Evaluator", layout="centered")

st.title("🧠 AI Response Quality Evaluation System")
st.write("Compare multiple AI responses and evaluate their quality.")

# -------------------------------
# 🔹 Manual Evaluation Section
# -------------------------------

st.header("✍️ Manual Evaluation")

prompt = st.text_area("Enter Prompt")

response1 = st.text_area("Response 1 (Good)")
response2 = st.text_area("Response 2 (Average)")
response3 = st.text_area("Response 3 (Bad)")

if st.button("Evaluate Responses"):

    if prompt and response1 and response2 and response3:

        result1 = evaluate_response(response1, prompt)
        result2 = evaluate_response(response2, prompt)
        result3 = evaluate_response(response3, prompt)

        results = pd.DataFrame([
            {"Response": "Response 1", **result1},
            {"Response": "Response 2", **result2},
            {"Response": "Response 3", **result3},
        ])

        st.subheader("📊 Evaluation Results")
        st.dataframe(results)

        best = results.loc[results['final_score'].idxmax()]

        st.success(f"🏆 Best Response: {best['Response']} (Score: {best['final_score']})")

    else:
        st.error("Please fill all fields")


# -------------------------------
# 🔹 Batch Evaluation Section
# -------------------------------

st.divider()
st.header("📂 Batch Evaluation from CSV")

results_df = None  # initialize to avoid crash

try:
    df = pd.read_csv("data/prompts.csv")

    if st.button("Run Batch Evaluation"):

        results_list = []

        for index, row in df.iterrows():
            batch_prompt = row["prompt"]

            r1 = evaluate_response(row["response_1"], batch_prompt)
            r2 = evaluate_response(row["response_2"], batch_prompt)
            r3 = evaluate_response(row["response_3"], batch_prompt)

            best_score = max(r1["final_score"], r2["final_score"], r3["final_score"])

            if best_score == r1["final_score"]:
                best = "Response 1"
            elif best_score == r2["final_score"]:
                best = "Response 2"
            else:
                best = "Response 3"

            results_list.append({
                "Prompt": batch_prompt,
                "R1 Score": r1["final_score"],
                "R2 Score": r2["final_score"],
                "R3 Score": r3["final_score"],
                "Best Response": best,
                "Max Score": best_score
            })

        results_df = pd.DataFrame(results_list)

        st.subheader("📊 Batch Results")
        st.dataframe(results_df)

        # Save results (important upgrade)
        results_df.to_csv("data/results.csv", index=False)
        st.success("✅ Results saved to data/results.csv")

except Exception as e:
    st.error(f"Error loading CSV: {e}")



if results_df is not None:
    st.subheader("📈 Score Comparison")

    chart_data = results_df[["R1 Score", "R2 Score", "R3 Score"]]
    st.bar_chart(chart_data)
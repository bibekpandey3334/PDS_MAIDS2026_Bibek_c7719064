
import gradio as gr
import pandas as pd
import pickle

# Load trained Random Forest model
with open("fraud_detection_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load training feature names
with open("feature_columns.pkl", "rb") as file:
    feature_columns = pickle.load(file)


# Fraud prediction function
def predict_fraud(step, transaction_type, amount,oldbalanceOrg, newbalanceOrig,oldbalanceDest, newbalanceDest,risk_level):
    transaction = pd.DataFrame([{
        "step": step,
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest,
        "Risk": risk_level
    }])

    # Convert categorical values into numbers
    transaction = pd.get_dummies(transaction,dtype=int)

    # Match the original training columns
    transaction = transaction.reindex(columns=feature_columns,fill_value=0)

    # Predict transaction
    prediction = model.predict(transaction)[0]

    # Calculate fraud probability
    fraud_index = list(model.classes_).index(1)

    probability = model.predict_proba(transaction)[0][fraud_index]

    if prediction == 1:
        result = "⚠️ Suspicious Transaction - Fraud Detected"
    else:
        result = "✅ Transaction Classified as Genuine"

    return result, f"{probability * 100:.2f}%"


# Create Gradio interface
with gr.Blocks() as app:

    gr.Markdown("# Mobile Money Fraud Detection System")

    gr.Markdown(
        "Enter transaction details to detect "
        "potential fraudulent activity using Machine Learning."
    )

    with gr.Row():

        with gr.Column():

            step = gr.Number(
                label="Transaction Step (Hour)",
                value=1
            )

            transaction_type = gr.Dropdown(
                choices=[
                    "CASH-IN",
                    "CASH-OUT",
                    "DEBIT",
                    "PAYMENT",
                    "TRANSFER"
                ],
                label="Transaction Type",
                value="TRANSFER"
            )

            amount = gr.Number(
                label="Transaction Amount",
                value=10000,
                minimum=0
            )

            risk_level = gr.Dropdown(
                choices=["Low", "Medium", "High"],
                label="Risk Level",
                value="Medium"
            )

        with gr.Column():

            oldbalanceOrg = gr.Number(
                label="Sender Previous Balance",
                value=20000
            )

            newbalanceOrig = gr.Number(
                label="Sender New Balance",
                value=10000
            )

            oldbalanceDest = gr.Number(
                label="Receiver Previous Balance",
                value=5000
            )

            newbalanceDest = gr.Number(
                label="Receiver New Balance",
                value=15000
            )

    predict_button = gr.Button(
        "Detect Fraud",
        variant="primary"
    )

    gr.Markdown("## Prediction Results")

    result = gr.Textbox(
        label="Transaction Status"
    )

    probability = gr.Textbox(
        label="Estimated Fraud Probability"
    )

    predict_button.click(
        fn=predict_fraud,
        inputs=[
            step,
            transaction_type,
            amount,
            oldbalanceOrg,
            newbalanceOrig,
            oldbalanceDest,
            newbalanceDest,
            risk_level
        ],
        outputs=[result, probability]
    )

# Launch application
if __name__ == "__main__":
    app.launch(share=True)

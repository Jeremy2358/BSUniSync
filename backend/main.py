
@app.get("/")
def home():

    return {
        "message": "BSUniSync Student Risk API is running",

        "model": MODEL_NAME,

        "status": "online",

        "version": API_VERSION,

        "training_data": "Synthetic demonstration data",

        "prediction_classes": [
            str(item)
            for item in model_classes
        ],

        "supported_endpoints": {
            "health": "/health",
            "individual_prediction": "/predict",
            "batch_prediction": "/predict-batch",
            "documentation": "/docs"
        }
    }


# ==========================================
# HEALTH CHECK ENDPOINT
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "online",

        "model_loaded": True,

        "model": MODEL_NAME,

        "version": API_VERSION,

        "features": features,

        "maximum_batch_size": MAX_BATCH_SIZE
    }


# ==========================================
# INDIVIDUAL STUDENT PREDICTION
# ==========================================

@app.post("/predict")
def predict_student_risk(student: StudentData):

    result = generate_prediction(student)

    return {
        **result,

        "model": MODEL_NAME,

        "probability_scale": "0_to_1",

        "disclaimer": MODEL_DISCLAIMER
    }


# ==========================================
# BATCH STUDENT PREDICTION
# ==========================================

@app.post("/predict-batch")
def predict_students_batch(
    request: BatchPredictionRequest
):

    predictions = generate_batch_predictions(
        request.students
    )

    at_risk_count = sum(
        1
        for result in predictions
        if result["prediction"] == "At Risk"
    )

    not_at_risk_count = sum(
        1
        for result in predictions
        if result["prediction"] == "Not At Risk"
    )

    total_students = len(predictions)

    at_risk_percentage = (
        round(
            at_risk_count / total_students * 100,
            2
        )
        if total_students
        else 0.0
    )

    not_at_risk_percentage = (
        round(
            not_at_risk_count / total_students * 100,
            2
        )
        if total_students
        else 0.0
    )

    return {
        "total_students": total_students,

        "predictions": predictions,

        "summary": {
            "at_risk": at_risk_count,

            "not_at_risk": not_at_risk_count,

            "at_risk_percentage":
                at_risk_percentage,

            "not_at_risk_percentage":
                not_at_risk_percentage
        },

        "model": MODEL_NAME,

        "probability_scale": "0_to_1",

        "disclaimer": MODEL_DISCLAIMER
    }

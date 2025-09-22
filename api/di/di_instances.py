import joblib

class Model:

    def predict(self, data):
        return {"prediction": "This is a mock prediction"}

def get_model():
    return Model()

# def get_xgb_model():
    # Placeholder for actual XGBoost model loading logic
    # clf = joblib.load("C:/Users/madri/Documents/maia/tractoducto/api/models/xgb_model.pkl")
    # return clf

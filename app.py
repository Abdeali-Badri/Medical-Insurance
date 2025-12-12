from flask import Flask, request, render_template
import pickle
import numpy as np

app = Flask(__name__)

try:
    model = pickle.load(open('model.pkl', 'rb'))
    print("✅ Model loaded successfully")
except Exception as e:
    print(f"❌ Model load error: {e}")
    model = None


@app.route('/')
def index():
    return render_template('frontend.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
       
        age = float(request.form['age'])
        sex = int(request.form['sex'])         
        bmi = float(request.form['bmi'])
        children = int(request.form['children'])
        smoker = int(request.form['smoker'])    
        region = int(request.form['region'])    
        
        gender_map = {0: 'Male', 1: 'Female'}
        smoker_map = {0: 'Yes', 1: 'No'}
        region_map = {0: 'Southeast', 1: 'Southwest', 2: 'Northeast', 3: 'Northwest'}
        
        gender_label = gender_map.get(sex, 'Unknown')
        smoker_label = smoker_map.get(smoker, 'Unknown')
        region_label = region_map.get(region, 'Unknown')
        
        input_data = np.array([[age, sex, bmi, children, smoker, region]])

       
        prediction = model.predict(input_data)[0]
        prediction = round(prediction, 2)

       
        return render_template(
            'frontend.html',
            prediction_text=f"Predicted Insurance Cost: ${prediction:,.2f}",
            # Pass all the input values back
            age=age,
            gender=gender_label,
            bmi=f"{bmi:.1f}",
            children=children,
            smoker=smoker_label,
            region=region_label,
            # Optional: Keep the original coded values too
            sex_code=sex,
            smoker_code=smoker,
            region_code=region
        )

    except Exception as e:
        return render_template(
            'frontend.html',
            prediction_text=f"Error: {str(e)}"
        )
        
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
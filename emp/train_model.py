import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv("employee_performance.csv")

df.columns = df.columns.str.strip()

if 'EmployeeID' in df.columns:
    df.drop('EmployeeID', axis=1, inplace=True)

numeric_cols = ['Age', 'YearsAtCompany', 'NumProjects', 'MonthlyIncome',
                'TrainingHours', 'AbsenteeismDays', 'SatisfactionScore']

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df.dropna(inplace=True)

categorical_cols = ['Gender', 'Department', 'EducationLevel', 'PerformanceRating']
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

X = df.drop('PerformanceRating', axis=1)
y = df['PerformanceRating']


assert X.dtypes.apply(lambda x: x.kind in 'iuf').all(), "Some features are still non-numeric"

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy Score:", accuracy)

joblib.dump(model, "employee_performance_model_v2.pkl")
joblib.dump(label_encoders, "label_encoders_v2.pkl")
print("Model and encoders saved successfully.")

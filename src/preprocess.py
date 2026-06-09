import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv('data/raw/survey.csv')

# Keep selected columns
columns = [
    'Age',
    'Gender',
    'Country',
    'family_history',
    'work_interfere',
    'remote_work',
    'tech_company',
    'benefits',
    'care_options',
    'wellness_program',
    'seek_help',
    'anonymity',
    'leave',
    'mental_health_consequence',
    'phys_health_consequence',
    'coworkers',
    'supervisor',
    'mental_health_interview',
    'phys_health_interview',
    'mental_vs_physical',
    'obs_consequence',
    'treatment'
]

df = df[columns]

# Remove unrealistic ages
df = df[(df['Age'] > 15) & (df['Age'] < 80)]

# Clean gender column
df['Gender'] = df['Gender'].str.lower()

male_terms = ['male', 'm', 'man', 'male-ish']
female_terms = ['female', 'f', 'woman']

df['Gender'] = df['Gender'].replace(male_terms, 'male')
df['Gender'] = df['Gender'].replace(female_terms, 'female')

df.loc[~df['Gender'].isin(['male', 'female']), 'Gender'] = 'other'

# Fill missing values
for col in df.columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Encode categorical columns
encoder = LabelEncoder()

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = encoder.fit_transform(df[col])

# Save cleaned dataset
df.to_csv(
    'data/cleaned/cleaned_mental_health.csv',
    index=False
)

print('Data cleaned successfully!')
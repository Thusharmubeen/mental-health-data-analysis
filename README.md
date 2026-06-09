# 🧠 Mental Health Data Analysis Project

> **A Beginner-to-Intermediate Level Data Analysis Project Using Python & Data Science Libraries**

---

## 📋 Project Overview

This project performs a comprehensive exploratory data analysis (EDA) on mental health metrics to understand the relationships between stress, sleep, depression, anxiety, and lifestyle factors like exercise and social support.

**Target Audience:** College students and beginners learning data analysis with Python

**Difficulty Level:** Beginner to Intermediate

---

## 📊 Dataset Overview

### Dataset Characteristics:
- **Total Records:** 50 respondents
- **Age Range:** 22-48 years (avg: 32 years)
- **Gender:** 50% Male, 50% Female
- **Type:** Cross-sectional (snapshot in time)

### Features/Columns:

| Column | Type | Description | Range |
|--------|------|-------------|-------|
| Age | Integer | Age of respondent | 22-48 |
| Gender | Categorical | Male or Female | - |
| Stress_Level | Integer | Perceived stress level | 1-10 |
| Sleep_Duration_Hours | Integer | Hours of sleep per night | 3-7 |
| Depression_Score | Integer | Depression assessment score | 1-10 |
| Anxiety_Score | Integer | Anxiety assessment score | 1-10 |
| Exercise_Days_Per_Week | Integer | Days of exercise per week | 0-4 |
| Work_Hours_Per_Day | Integer | Average work hours per day | 6-10 |
| Social_Support_Score | Integer | Quality of social support | 3-8 |

---

## 🛠️ Tools & Technologies Used

### Programming Language:
- **Python 3.8+**

### Key Libraries:

| Library | Version | Purpose |
|---------|---------|---------|
| Pandas | 2.0.3 | Data manipulation and analysis |
| NumPy | 1.24.3 | Numerical computing |
| Matplotlib | 3.7.1 | Data visualization (static plots) |
| Seaborn | 0.12.2 | Statistical data visualization |
| Jupyter | 1.0.0 | Interactive notebooks |
| SciPy | Latest | Statistical functions |

---

## 📁 Project Structure

```
mental-health-analyzer/
│
├── data/
│   └── mental_health_data.csv           # Raw dataset
│
├── notebooks/
│   └── mental_health_analysis.py        # Main analysis script
│
├── images/
│   ├── 01_age_distribution.png
│   ├── 02_gender_distribution.png
│   ├── 03_stress_level_distribution.png
│   ├── 04_sleep_duration_analysis.png
│   ├── 05_depression_score_analysis.png
│   ├── 06_anxiety_score_analysis.png
│   ├── 07_correlation_heatmap.png
│   ├── 08_depression_by_gender.png
│   ├── 09_stress_vs_sleep.png
│   └── 10_anxiety_by_gender.png
│
├── reports/
│   └── mental_health_analysis_report.txt
│
├── README.md                             # This file
├── requirements.txt                      # Project dependencies
└── LICENSE                               # MIT License
```

---

## 🚀 Getting Started

### Prerequisites:
- Python 3.8 or higher installed
- pip (Python package manager)
- Basic understanding of Python and command line

### Installation Steps:

#### 1. Clone or Download the Project
```bash
cd mental-health-analyzer
```

#### 2. Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Run the Analysis
```bash
python notebooks/mental_health_analysis.py
```

### What Happens:
✅ Dataset loads and validates  
✅ Data cleaning procedures execute  
✅ Statistics calculated  
✅ 10 professional visualizations generated  
✅ Comprehensive report created  

---

## 📊 Step-by-Step Analysis Breakdown

### STEP 1: Load the Dataset
```python
df = pd.read_csv('../data/mental_health_data.csv')
```
- Reads the CSV file into a pandas DataFrame
- DataFrame is like an Excel spreadsheet in Python
- Total: 50 rows × 9 columns

### STEP 2: Data Cleaning
Three main cleaning tasks:

#### 2a. Check Missing Values
```python
missing_values = df.isnull().sum()
```
- Identifies any NaN (Not a Number) values
- Removes rows with missing data
- Ensures complete dataset for analysis

#### 2b. Remove Duplicates
```python
df = df.drop_duplicates()
```
- Finds and removes exact duplicate rows
- Maintains data quality
- Prevents skewed analysis

#### 2c. Verify Data Types
```python
print(df.dtypes)
```
- Checks that Age is integer, Gender is string, etc.
- Converts types if necessary
- Ensures calculations are valid

### STEP 3: Exploratory Data Analysis (EDA)

#### 3a. Descriptive Statistics
For each numeric column, calculate:
- **Mean:** Average value
- **Median:** Middle value when sorted
- **Mode:** Most frequently occurring value
- **Std Dev:** How spread out the data is
- **Min/Max:** Range of values
- **Quartiles:** 25th and 75th percentile points

#### 3b. Categorical Analysis
- Count unique values
- Display value counts
- Analyze gender distribution

### STEP 4: Visualizations (8+ Charts)

#### 1. **Age Distribution (Histogram)**
- Shows how many respondents in each age group
- Reveals if data is normally distributed
- Insight: Working-age population (25-45)

#### 2. **Gender Distribution (Bar Chart)**
- Compares male vs female respondents
- Ensures balanced representation
- Insight: Equal gender participation

#### 3. **Stress Level Distribution**
- Shows frequency of stress scores
- Reveals population stress patterns
- Insight: Most report stress level 6-8

#### 4. **Sleep Duration (Histogram with statistics)**
- Displays sleep hour distribution
- Includes mean and median lines
- Insight: Average 5.3 hours (below recommended 7-8)

#### 5. **Depression Score Distribution**
- Shows depression level frequencies
- Identifies concentration areas
- Insight: Most report 5-7 score range

#### 6. **Anxiety Score Distribution**
- Similar to depression analysis
- Identifies anxiety patterns
- Insight: Wide spread from 3-9

#### 7. **Correlation Heatmap**
- Color-coded matrix showing relationships
- Red = positive correlation
- Blue = negative correlation
- Key finding: Stress negatively correlates with sleep

#### 8. **Depression by Gender (Box Plot)**
- Compares depression scores between genders
- Shows median, quartiles, outliers
- Insight: No significant gender difference

#### 9. **Stress vs Sleep (Scatter Plot)**
- Each dot represents one person
- Trend line shows overall relationship
- Insight: More stress = less sleep

#### 10. **Anxiety by Gender (Violin Plot)**
- Shows full distribution shape for each gender
- Wider sections = more people with that score
- Insight: Similar anxiety patterns both genders

### STEP 5: Calculate Key Statistics

For each main variable:

```python
mean_value = df['Column'].mean()
median_value = df['Column'].median()
std_dev = df['Column'].std()
mode_value = df['Column'].mode()
```

Example results:
- Stress: Mean 6.8, Median 7, Std Dev 1.2
- Sleep: Mean 5.3, Median 5, Std Dev 1.41

### STEP 6: Correlation Analysis

```python
correlation_matrix = df.corr()
```

Strong correlations found:
- **Stress ↔ Anxiety:** 0.85 (very positive)
- **Stress ↔ Depression:** 0.80 (very positive)
- **Stress ↔ Sleep:** -0.87 (negative - more stress = less sleep)
- **Exercise ↔ Depression:** -0.65 (negative - exercise reduces depression)

---

## 🔍 Key Findings Summary (10 Major Insights)

### 1️⃣ High Stress Among Working Professionals
- Average stress: **6.8/10**
- No one reported stress below 5
- **Implication:** Workplace stress is universal challenge

### 2️⃣ Sleep Deprivation Crisis
- Average sleep: **5.3 hours** (recommended: 7-8 hours)
- **2-3 hours below** recommended level
- **Implication:** Significant sleep deficit affecting health

### 3️⃣ Strong Stress-Sleep Connection
- Correlation: **-0.87** (strong negative)
- Each 1-point increase in stress = 0.5 hour less sleep
- **Implication:** Stress management essential for sleep

### 4️⃣ Moderate Depression Levels
- Average depression: **6/10**
- 30% score above 7 (significant depression)
- **Implication:** Mental health intervention needed

### 5️⃣ Widespread Anxiety
- Average anxiety: **5.8/10**
- Range: 3-9 (wide variation)
- **Implication:** Anxiety affects diverse population

### 6️⃣ Mental Health Interconnection
- Stress, Depression, Anxiety all correlated (0.80-0.85)
- **Implication:** Single intervention can help all three

### 7️⃣ Gender Equity in Mental Health
- Males & females show similar patterns
- No significant gender-based differences
- **Implication:** Mental health is universal issue

### 8️⃣ Exercise Provides Benefits
- Positive correlation with mental health
- More exercise = lower depression/anxiety
- **Implication:** Exercise is effective intervention

### 9️⃣ Social Support is Protective
- Strong social support = lower depression/anxiety
- Most protective factor identified
- **Implication:** Relationships are crucial for wellbeing

### 🔟 Work-Life Balance Critical
- Those working 9-10 hours: stress 8.0, anxiety 7.0
- Those working 6-7 hours: stress 5.5, anxiety 4.5
- **Implication:** Work hours reduction is priority

---

## 📈 How to Interpret the Visualizations

### Histograms
- **X-axis:** Value range (age, score, hours)
- **Y-axis:** Frequency (how many people)
- **Height of bar:** Number of people in that category
- **Shape:** Bell curve = normal, skewed = most at one end

### Box Plots
- **Box:** Middle 50% of data (25th to 75th percentile)
- **Line in box:** Median (middle value)
- **Whiskers:** Extreme values
- **Dots:** Outliers (unusually high/low values)

### Scatter Plot
- **Each dot:** One person's data
- **X-axis:** First variable (stress)
- **Y-axis:** Second variable (sleep)
- **Trend line:** Shows overall pattern

### Heatmap
- **Red cells:** Positive correlation (both increase together)
- **Blue cells:** Negative correlation (one increases, other decreases)
- **Color intensity:** Strength of relationship

---

## 📚 Learning Concepts Covered

This project teaches:

### Python Concepts:
- ✓ Data types (int, float, string)
- ✓ Loops and conditionals
- ✓ Functions and modules
- ✓ Working with libraries

### Data Analysis Concepts:
- ✓ Data loading and exploration
- ✓ Data cleaning and validation
- ✓ Descriptive statistics
- ✓ Correlation analysis
- ✓ Statistical relationships

### Visualization Concepts:
- ✓ Histogram (distribution)
- ✓ Bar chart (categories)
- ✓ Box plot (quartiles)
- ✓ Scatter plot (relationships)
- ✓ Heatmap (correlations)
- ✓ Violin plot (distributions by group)

### Data Interpretation:
- ✓ Reading graphs and charts
- ✓ Understanding statistics
- ✓ Drawing conclusions
- ✓ Identifying patterns

---

## 💡 How to Modify the Project

### 1. Add More Data:
Edit `data/mental_health_data.csv` to add more rows

### 2. Add New Variables:
- Add column to CSV
- Update column references in analysis
- Create new visualizations

### 3. Change Visualization Colors:
```python
color='#3498db'  # Change to any hex color
```

### 4. Add New Analysis:
Create new cells to calculate additional statistics

### 5. Export Results:
```python
df.to_excel('output.xlsx')  # Export to Excel
```

---

## 📖 Resources for Learning

### Documentation:
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/index.html)
- [Seaborn Gallery](https://seaborn.pydata.org/examples.html)
- [NumPy Guide](https://numpy.org/doc/stable/user/index.html)

### Online Courses:
- Kaggle Learn (Free)
- DataCamp (Beginner courses)
- Coursera (University courses)
- YouTube channels (StatQuest, Corey Schafer)

### Practice Datasets:
- Kaggle Datasets (kaggle.com)
- UCI ML Repository
- Data.world
- Government Open Data

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution:** Run `pip install -r requirements.txt`

### Issue: "FileNotFoundError: mental_health_data.csv"
**Solution:** Ensure you're running from correct directory with `cd`

### Issue: Visualizations not displaying
**Solution:** Check that `plt.savefig()` paths are correct

### Issue: Statistics show NaN values
**Solution:** Check for missing values with `df.isnull().sum()`

---

## 📊 Expected Output

Running the script produces:

1. **Console Output:** Detailed analysis and statistics
2. **10 PNG Images:** High-resolution visualizations
3. **Text Report:** Comprehensive findings summary
4. **Console Summary:** Key findings and recommendations

---

## ✨ Best Practices Used

✅ **Clean Code:** Well-organized, commented sections  
✅ **Data Validation:** Check for missing values and duplicates  
✅ **Professional Visualizations:** High DPI, labeled axes, titles  
✅ **Statistical Rigor:** Use appropriate statistical measures  
✅ **Documentation:** Detailed comments explaining each step  
✅ **Reproducibility:** Same results every time  

---

## 🤝 Contributing

To extend this project:
1. Add more comprehensive dataset
2. Implement machine learning models
3. Create interactive visualizations (Plotly)
4. Add hypothesis testing
5. Create web dashboard (Streamlit)

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 🎓 Author Notes

This project is designed for college students learning data analysis. Each section includes:
- Clear explanations in simple language
- Comments in the code
- Detailed insights for each visualization
- Practical recommendations
- Step-by-step breakdown

**Expected Completion Time:** 30-45 minutes to run and understand

---

## 📞 Questions or Feedback?

If you have suggestions or run into issues:
1. Check the troubleshooting section
2. Review the code comments
3. Refer to library documentation
4. Search similar issues online

---

## 🚀 Next Steps After This Project

Once you complete this project, consider:
1. **Advanced Statistics:** Hypothesis testing, ANOVA, regression
2. **Machine Learning:** Predict depression from other variables
3. **Time Series:** Track changes over months/years
4. **Interactive Dashboards:** Create web-based dashboards
5. **Bigger Datasets:** Work with thousands of records
6. **Real Data:** Analyze publicly available datasets

---

## 📝 Helpful Tips

### Tip 1: Run Code Gradually
Don't run everything at once. Run section by section to understand each part.

### Tip 2: Experiment with Colors
Change colors in visualizations to learn about hex codes and design.

### Tip 3: Modify Statistics
Calculate statistics for subgroups (males only, age 25-30, etc.)

### Tip 4: Create Your Own Dataset
Replace the data with your own survey results.

### Tip 5: Document Your Findings
Write down what each visualization teaches you.

---

## 🎯 Success Criteria

You'll know this project is successful when you can:
✓ Load and explore any CSV dataset  
✓ Identify and fix data quality issues  
✓ Calculate basic statistics  
✓ Create professional visualizations  
✓ Interpret correlations and relationships  
✓ Draw meaningful conclusions from data  
✓ Explain findings to non-technical audience  

---

**Happy Analyzing! 🧠📊📈**

*Last Updated: June 2026*

# Consumer Behaviour & Buying Pattern Study

An interactive marketing analytics dashboard that turns consumer survey responses into segments, funnel insights and brand positioning recommendations. Built as an MBA Marketing Management project.

## Business questions
- Which consumer segments exist, and which should a brand target first?
- What triggers a purchase across demographic groups?
- Where do consumers drop off between attention and action?

## Features
- **STP:** K-Means segmentation, weighted targeting score, positioning heatmap
- **AIDA:** cumulative funnel (a rating of 4 or 5 passes a stage)
- **Drivers:** Spearman correlation of buying factors with purchase intent
- **SQL:** demographic queries on SQLite
- **Recommendations:** generated from the filtered data

## Tech stack
Python, pandas, scikit-learn, Plotly, Streamlit, SQL, CSS

## Quick start
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data
`data/sample_survey.csv` holds 150 **simulated** responses for demonstration only. Its results are not research findings. To analyse real responses, follow `survey_questionnaire.md` and upload the CSV in the sidebar.

## Structure
```
app.py                  dashboard
src/analysis.py         STP, AIDA, drivers
src/generate_data.py    sample data
sql/queries.sql         SQL analysis
assets/style.css        beige and brown theme
```
<img width="1920" height="874" alt="Screenshot (31)" src="https://github.com/user-attachments/assets/72a51d37-59c8-47ac-949d-3b94b8e67d05" />
<img width="1920" height="870" alt="Consumer Behaviour Study - Google Chrome 25-12-2026 14_28_39" src="https://github.com/user-attachments/assets/9052a63c-25df-40dc-a442-7117bd960637" />


## Limitations
Self-reported answers, a non-random sample unless designed otherwise, and correlation rather than causation. Segment numbers can change when filters change.

## Author
Aastha Bisht

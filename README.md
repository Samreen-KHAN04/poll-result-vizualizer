📊 Poll Results Visualizer
A Professional End-to-End Survey Analysis Pipeline

The Poll Results Visualizer is a high-performance data dashboard designed to transform raw, messy survey data into structured, professional insights. This project addresses the "Garbage In, Garbage Out" problem by providing an integrated data audit and cleaning suite before generating advanced, monochromatic visualizations tailored for non-technical stakeholders.

🚀 Key Features
🛠️ Data Audit & Cleaning Suite
Dynamic Source Naming: Automatically pulls the dataset name to customize all chart titles and report headers for a tailored feel.

Integrity Metrics: A real-time audit panel showing total responses, duplicates removed, and cleaning status (Raw vs. Verified).

Automated Preprocessing: Standardizes headers (Title Case), removes underscores, strips whitespace, and handles missing values automatically.

📈 Precision Visualizations
Chronological Time Sorting: Smart logic that detects "Time" columns and converts raw numbers into an understandable 12-hour AM/PM format (e.g., 1:00 PM instead of 13).

Monochromatic Professionalism: Charts use a clean, single-blue palette (#2E86C1) and sequential scales to ensure focus remains on data trends rather than distracting colors.

Whole Number Enforcement: All axes are forced to integer values to prevent confusing decimals like "1.5 people" or "18.0 years".

Readability Focus: X-axis labels are automatically rotated by 45° to prevent overlapping and ensure clarity for dense datasets.

💬 Qualitative Feedback Analysis
Interactive Word Maps: Generates blue-scale word clouds highlighting common sentiments in open-ended text responses.

Keyword Frequency Tables: Provides a top-keywords table next to the word cloud for precise quantitative tracking of text data.

🛠️ Tech Stack
Frontend/App Framework: Streamlit

Data Science Library: Pandas (DataFrames, Cleaning, Binning)

Interactive Plotting: Plotly Express (Bar & Donut Charts)

Text Processing: WordCloud, Matplotlib
```
📂 Project Structure
Plaintext
Poll-Results-Visualizer/
├── app/
│   └── main.py         # Main Streamlit application script
├── data/               # Folder for sample .csv datasets
├── screenshots/        # Project visual documentation
├── requirements.txt    # Project dependencies
└── README.md           # Professional project documentation
⚙️ Installation & Usage
Clone the Repo:

Bash
git clone https://github.com/yourusername/poll-visualizer.git
cd poll-visualizer
Install Requirements:

Bash
pip install streamlit pandas plotly wordcloud matplotlib
Launch the Dashboard:

Bash
streamlit run app/main.py

```

🤝 Acknowledgments
Mentor: Umesh Yadav, for guidance on professional data pipelines and industry standards.


# Earthquake Comment Classification - Ekşi Sözlük Analysis

This project analyzes earthquake-related comments from Ekşi Sözlük about the February 6, 2023 Kahramanmaraş earthquake using the Gemma2 9B model for classification into 4 categories.

## Research Paper

**DOI**: https://doi.org/10.17694/bajece.1652268

## Project Workflow

### 1. Data Collection
**File**: `data_scraper.py`
- Scrapes earthquake comments from Ekşi Sözlük
- Default URL: https://eksisozluk.com/6-subat-2023-kahramanmaras-depremi--7568601
- Saves data in CSV format

### 2. Data Processing
**File**: `data_processor.py`
- Performs random sampling from datasets
- Creates balanced datasets for analysis
- Handles Excel formatting and data manipulation

### 3. Model Explanation
**File**: `Model_Explanier.py`
- Generates explanations for each comment using Gemma2 model
- Provides detailed reasoning for 4 categories
- Makes model decisions transparent

### 4. Performance Analysis
**File**: `Performance_Evaluator.py`
- Creates confusion matrices
- Calculates accuracy, precision, recall, F1-score
- Compares model and manual evaluations

## Categories

1. **Sourced Information** - Information from reliable sources
2. **Emotional Response** - Personal emotional expressions
3. **Social Inference** - Social consequences and inferences
4. **Personal Experience** - Individual experiences

## Requirements

```bash
pip install selenium pandas ollama langchain-ollama scikit-learn matplotlib prettytable openpyxl
```

## Usage

1. Data collection: `python data_scraper.py`
2. Data processing: `python data_processor.py`
3. Model explanation: `python Model_Explanier.py`
4. Performance analysis: `python Performance_Evaluator.py`

## Results

Accuracy rates achieved in the research paper:
- Social Inference: 0.99
- Sourced Information: 0.98
- Personal Experience: 0.88
- Emotional Response: 0.83

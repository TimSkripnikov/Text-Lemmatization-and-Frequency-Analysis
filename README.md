# Text Lemmatization and Frequency Analysis

### Overview

This project provides a **command-line tool** for text **lemmatization** and **frequency analysis** in **English** and **Russian**.
The program reads text from an input file, performs preprocessing and lemmatization, counts lemma frequencies, and saves a **bar plot (PNG)** with the most frequent lemmas.

---

### Installation

1. Clone the repository (or copy the script).
2. Create a virtual environment and activate it (or an other virtual environment):

   ```bash
   python3 -m venv venv
   source venv/bin/activate      
   ```
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Download the spaCy English model:

   ```bash
   python -m spacy download en_core_web_sm
   ```

---

### Requirements (`requirements.txt`)

```txt
spacy
pymorphy3
nltk
matplotlib
```

---

### Usage

Basic usage:

```bash
python3 main.py input.txt
```

The resulting plot will be saved to:

```
results/frequency_plot.png
```

You can also specify a custom output file:

```bash
python3 main.py input.txt way/to/my_output/plot.png
```

---

### Output

* Default output directory: **`results/`**
* Default filename: **`frequency_plot.png`**
* Example output:

  ```
  results/frequency_plot.png
  ```

---

### Example


![Frequency Plot](results/frequency_plot.png)

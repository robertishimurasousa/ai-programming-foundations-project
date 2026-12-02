# AI Programming Foundations

This is Project 1 of the AI Mastery Capstone for the Master of Science in Artificial Intelligence program offered by Udacity in collaboration with Woolf.

This notebook explores how alcohol content and volatile acidity vary across sensory quality scores in Portuguese red Vinho Verde. It checks the input data, compares groups, and tests how much exact repeated rows affect the findings. The same workflow provides a starting point for preparing and auditing data before future machine learning work.

The notebook uses the [red Vinho Verde subset of UCI Wine Quality](https://archive.ics.uci.edu/dataset/186/wine+quality). The [source CSV](winequality-red.csv) is included beside the notebook.

## Run the notebook

Use Python 3.12 and a fresh virtual environment. From the repository directory, run:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook data_workflow.ipynb
```

In Jupyter, select the kernel from the environment you just created and choose **Restart Kernel and Run All Cells**. Run the behavior tests with `python -m unittest discover -s tests -v`.

[Security policy](SECURITY.md) · [License and dataset attribution](LICENSE.md)

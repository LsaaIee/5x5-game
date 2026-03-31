# Introduction to Artificial Intelligence
## Assignment 1 README

---

### Setup Instructions

Ensure to have Python installed. Run the following command to verify if Python is installed in the terminal:
```bash
python --version
```
If Python is not installed, download it from <http://python.org>. No external packages or pip installations are requried. 

### Dependencies

This project is entirely built using Python's standard library. 
* Language requirement: Python 3.10+

### How to Run

Execute following instruction from the terminal to view the summary statistics:
```bash
python main.py
```

To view a step-by-step visualization of the board, change line 79 in the `main.py` file from `visualize=False` to `visualize=True` and execute the same instruction above.

To test various depth limits, change line 47 in the `agents.py` file from `depth_limit = 3` to `depth_limit = 4` or `depth_limit = 6` and execute the same instruction above. 
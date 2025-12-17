# 🚀 Installation & Setup Guide

## Prerequisites

- **Python:** Version 3.8 or higher
- **OS:** Windows, macOS, or Linux
- **RAM:** 4GB minimum (8GB recommended)
- **Disk Space:** 2GB minimum

## Step 1: Install Python

### Windows
1. Download from https://www.python.org/downloads/
2. Run the installer
3. **IMPORTANT:** Check "Add Python to PATH"
4. Click "Install Now"
5. Verify: Open Command Prompt and type: `python --version`

### macOS
```bash
# Using Homebrew
brew install python3

# Or download from python.org
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

## Step 2: Create a Virtual Environment

Virtual environments isolate your project dependencies.

### Windows
```bash
# Create virtual environment
python -m venv ml_env

# Activate it
ml_env\Scripts\activate
```

### macOS/Linux
```bash
# Create virtual environment
python3 -m venv ml_env

# Activate it
source ml_env/bin/activate
```

You should see `(ml_env)` in your terminal prompt.

## Step 3: Install Required Libraries

```bash
# Upgrade pip
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

Or manually:
```bash
pip install numpy pandas scikit-learn matplotlib seaborn jupyter tensorflow
```

### What Each Library Does

| Library | Purpose |
|---------|---------|
| **NumPy** | Mathematical operations, arrays |
| **Pandas** | Data manipulation, DataFrames |
| **Scikit-learn** | Machine learning algorithms |
| **Matplotlib** | Creating visualizations |
| **Seaborn** | Advanced visualizations |
| **Jupyter** | Interactive notebooks |
| **TensorFlow** | Deep learning, neural networks |
| **Keras** | High-level neural network API |

## Step 4: Verify Installation

Create a test file `test_setup.py`:

```python
print("Testing Python packages...\n")

try:
    import numpy as np
    print("✅ NumPy version:", np.__version__)
except ImportError:
    print("❌ NumPy not installed")

try:
    import pandas as pd
    print("✅ Pandas version:", pd.__version__)
except ImportError:
    print("❌ Pandas not installed")

try:
    import sklearn
    print("✅ Scikit-learn version:", sklearn.__version__)
except ImportError:
    print("❌ Scikit-learn not installed")

try:
    import matplotlib
    print("✅ Matplotlib version:", matplotlib.__version__)
except ImportError:
    print("❌ Matplotlib not installed")

try:
    import tensorflow as tf
    print("✅ TensorFlow version:", tf.__version__)
except ImportError:
    print("❌ TensorFlow not installed")

print("\n🎉 All libraries installed successfully!")
```

Run it:
```bash
python test_setup.py
```

## Step 5: Install Jupyter Notebook

```bash
pip install jupyter notebook
```

## Step 6: Start Using the Project

### Option A: Using Jupyter Notebooks (Recommended for Learning)

```bash
# Navigate to project directory
cd "C:\Users\NEW\siddu\ML projects\AI_Basics_Beginners"

# Start Jupyter
jupyter notebook
```

This opens a browser with Jupyter interface. You can then:
1. Navigate to `02_Practical_Examples`
2. Click on a notebook file (`.ipynb`)
3. Run cells by pressing Shift+Enter

### Option B: Using Python Scripts

```bash
python script_name.py
```

### Option C: Using VS Code

1. Install VS Code from https://code.visualstudio.com
2. Install Python extension
3. Open the project folder
4. Select Python interpreter (your virtual environment)
5. Open and run files

## 🐍 Virtual Environment Management

### Activate (Every time you work)
```bash
# Windows
ml_env\Scripts\activate

# macOS/Linux
source ml_env/bin/activate
```

### Deactivate (When done)
```bash
deactivate
```

### View installed packages
```bash
pip list
```

### Install a new package
```bash
pip install package_name
```

### Save requirements
```bash
pip freeze > requirements.txt
```

## 🐛 Troubleshooting

### Problem: "Python not recognized"
**Solution:**
- Restart command prompt
- Check that Python is in PATH
- Reinstall Python and check "Add to PATH"

### Problem: "No module named 'numpy'"
**Solution:**
```bash
# Make sure virtual environment is activated
# Then reinstall
pip install numpy
```

### Problem: Jupyter doesn't start
**Solution:**
```bash
# Install again
pip install --upgrade jupyter notebook

# Try starting with more verbosity
jupyter notebook --NotebookApp.token='' --NotebookApp.password=''
```

### Problem: GPU not detected (TensorFlow)
**Solution:**
This is optional for beginners. CPU training is fine for learning.

## 📦 Alternative: Using Anaconda

Anaconda is a complete Python distribution with pre-installed libraries.

### Install Anaconda
1. Download from https://www.anaconda.com/download
2. Run installer
3. Accept defaults

### Create Environment
```bash
conda create -n ml_env python=3.8
conda activate ml_env
```

### Install Libraries
```bash
conda install numpy pandas scikit-learn matplotlib seaborn jupyter tensorflow
```

## 🎯 Quick Setup (Copy-Paste)

### Windows (Complete Setup)
```bash
# 1. Install Python 3.8+ from python.org

# 2. Create virtual environment
python -m venv ml_env
ml_env\Scripts\activate

# 3. Upgrade pip
python -m pip install --upgrade pip

# 4. Install all requirements
pip install -r requirements.txt

# 5. Test
python test_setup.py

# 6. Start Jupyter
jupyter notebook
```

### macOS/Linux (Complete Setup)
```bash
# 1. Install Python
# Already installed on macOS, use: brew install python3

# 2. Create virtual environment
python3 -m venv ml_env
source ml_env/bin/activate

# 3. Upgrade pip
python -m pip install --upgrade pip

# 4. Install all requirements
pip install -r requirements.txt

# 5. Test
python test_setup.py

# 6. Start Jupyter
jupyter notebook
```

## 📝 First Steps After Installation

1. **Activate Virtual Environment** (every session)
   ```bash
   ml_env\Scripts\activate  # Windows
   source ml_env/bin/activate  # macOS/Linux
   ```

2. **Start Jupyter**
   ```bash
   jupyter notebook
   ```

3. **Read the README**
   Open and read `README.md`

4. **Start with Theory**
   Read `01_Theory/01_What_is_AI_and_ML.md`

5. **Run First Notebook**
   Open `02_Practical_Examples/01_Data_Loading_and_Exploration.ipynb`

6. **Experiment!**
   Modify cells, run them, see what happens

## 💡 Tips

- Always activate the virtual environment before working
- Restart Jupyter if you install new packages
- Check library versions match documentation examples
- Use `pip freeze` to save your environment
- Keep your environment clean, uninstall unused packages

## ✅ You're Ready!

Once you see:
```
✅ NumPy version: ...
✅ Pandas version: ...
✅ Scikit-learn version: ...
✅ Matplotlib version: ...
✅ TensorFlow version: ...

🎉 All libraries installed successfully!
```

You're ready to start learning! 🚀

---

**Need help?** 
- Check the documentation of individual libraries
- Google your error message
- Ask in ML communities (Reddit r/learnmachinelearning, Stack Overflow)

Happy Learning! 📚

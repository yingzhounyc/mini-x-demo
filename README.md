# Mini-X Demo - Setup and Execution Guide

## Prerequisites
- Python 3.7 or higher
- An OpenAI API key (get one at https://platform.openai.com/api-keys)

## Setup Instructions

### 1. Create a Virtual Environment

Navigate to your project directory:
```bash
cd /Users/yingzhou/Documents/Python_Programs/mini-x-demo
```

Create a virtual environment:
```bash
python3 -m venv venv
```

### 2. Activate the Virtual Environment

On macOS/Linux:
```bash
source venv/bin/activate
```

On Windows:
```bash
venv\Scripts\activate
```

You should see `(venv)` appear at the beginning of your terminal prompt.

### 3. Install Required Packages
```bash
pip install openai
```

### 4. Set Your OpenAI API Key

**Option A: Temporary (for current terminal session only)**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**Option B: Permanent (recommended)**

Add to your shell configuration file:

For zsh (default on macOS):
```bash
echo 'export OPENAI_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

For bash:
```bash
echo 'export OPENAI_API_KEY="your-api-key-here"' >> ~/.bash_profile
source ~/.bash_profile
```

### 5. Run the Program
```bash
python3 mini-x-demo.py
```

## Troubleshooting

**If you get "command not found: python3":**
- Try `python` instead of `python3`

**If you get API key errors:**
- Verify your key is set: `echo $OPENAI_API_KEY`
- Make sure there are no extra spaces or quotes in your key

**To deactivate the virtual environment when done:**
```bash
deactivate
```

## Project Structure
```
mini-x-demo/
├── venv/                 # Virtual environment (don't commit this)
├── mini-x-demo.py        # Main program file
└── README.md             # This file
```

## Notes

- Always activate the virtual environment before running the program
- Never commit your API key to version control
- Keep your OpenAI API key secure and private

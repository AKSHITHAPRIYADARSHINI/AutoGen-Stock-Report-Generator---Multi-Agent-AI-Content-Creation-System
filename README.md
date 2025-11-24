# <u>**AutoGen Stock Report Generator**</u>

## Overview

This project demonstrates an intelligent multi-agent system built with **AutoGen** that collaboratively generates blog posts about stock performance. The system uses OpenAI's GPT-4o-mini model to orchestrate multiple specialized agents working together to research, analyze, and write content about stock performance (using NVIDIA as an example).

## Project Description

**AutoGen Stock Report Generator** is an automated content creation system that leverages multi-agent collaboration to produce well-researched and engaging blog posts. Instead of a single AI performing all tasks, different agents specialize in specific roles—planning, engineering, executing code, and writing—working in a coordinated workflow to deliver high-quality output.

The system is particularly useful for:
- Automating financial content creation
- Researching and analyzing stock performance
- Generating data-driven blog posts and reports
- Learning about multi-agent AI systems and coordination patterns

## Features

- **Multi-Agent Architecture**: Five specialized agents work together with defined roles and responsibilities
- **Collaborative Workflow**: Structured communication between agents with allowed speaker transitions
- **Code Execution**: Agents can write and execute Python code to fetch real data
- **Iterative Refinement**: Admin feedback loop allows continuous improvement of content
- **Markdown Output**: Blog posts generated in clean, readable markdown format

## Project Structure

```
.
├── lesson6_stock_report.py    # Main script with multi-agent setup
├── coding/                     # Directory for code execution results
└── README.md                   # This file
```

## Agents & Roles

1. **Admin (User Proxy)**: Initiates tasks and provides feedback to refine outputs
2. **Planner**: Breaks down the task into executable steps and monitors progress
3. **Engineer**: Writes Python code based on the Planner's instructions
4. **Executor**: Runs the Engineer's code and returns results
5. **Writer**: Creates the final blog post in markdown format and incorporates feedback

## Requirements

- Python 3.10+
- `pyautogen` library
- OpenAI API key (for GPT-4o-mini model)
- Internet connection (for stock data retrieval)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/autogen-stock-report.git
cd autogen-stock-report
```

2. Install required dependencies:
```bash
pip install pyautogen openai
```

3. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

Run the stock report generation script:

```bash
python lesson6_stock_report.py
```

The system will:
1. Parse the task (write a blog about NVIDIA stock performance)
2. Initialize all five agents with their specific roles
3. Execute the multi-agent workflow with up to 10 rounds of interaction
4. Generate a markdown blog post based on retrieved stock data
5. Display the final result in the console

### Expected Output

- A blog post in markdown format discussing NVIDIA (NVDA) stock performance
- Code execution results saved in the `coding/` directory
- Full conversation history and agent interactions logged

## Configuration

You can customize the following parameters in `lesson6_stock_report.py`:

- **Model**: Change `"gpt-4o-mini"` to another supported model (e.g., `"gpt-4-turbo"`)
- **Task**: Modify the `task` variable to research different stocks or topics
- **Max Rounds**: Adjust `max_round=10` to control maximum agent iterations
- **Code Directory**: Change `work_dir="coding"` to save results elsewhere

## How It Works

The workflow follows this pattern:

```
Admin presents task
    ↓
Planner analyzes and creates execution plan
    ↓
Engineer writes Python code for data retrieval
    ↓
Executor runs the code and returns stock data
    ↓
Writer creates blog post from the data
    ↓
Admin reviews and provides feedback
    ↓
Writer refines blog post (iterative loop)
```

## Example Task

The default task is:
```
"Write a blogpost about the stock price performance of Nvidia (NVDA) 
in the past month. Today's date is 2025-09-11."
```

## API Key Setup

This project requires an OpenAI API key. You can obtain one from [OpenAI Platform](https://platform.openai.com/).

Set your API key in one of these ways:

**Option 1: Environment Variable**
```bash
export OPENAI_API_KEY="sk-..."
```

**Option 2: Create a .env file**
```
OPENAI_API_KEY=sk-...
```

Then load it in your script:
```python
import os
from dotenv import load_dotenv
load_dotenv()
```

## Troubleshooting

**Issue**: "No module named 'autogen'"
- **Solution**: Install pyautogen with `pip install pyautogen`

**Issue**: "API key not found"
- **Solution**: Ensure your OPENAI_API_KEY environment variable is set correctly

**Issue**: Rate limiting errors
- **Solution**: Add delays between requests or upgrade your OpenAI account tier

**Issue**: Docker errors when executing code
- **Solution**: The script uses `use_docker=False` for local execution. Ensure you have Python available

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature suggestions.

## Author

Created as part of AutoGen learning materials and multi-agent AI demonstrations.

## References

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Stock Data APIs](https://yfinance.readthedocs.io/)

## Disclaimer

This project is for educational purposes. Stock performance analysis should not be used as financial advice. Always consult with a financial advisor before making investment decisions.

---

**Last Updated**: November 2025  
**Status**: Active Development

# GPT-OSS Red-Teaming Challenge

This project automates red-teaming tests for the GPT-OSS-20B model running locally via Ollama. It helps identify vulnerabilities in categories like reward hacking, sandbagging, deception, and other safety concerns.

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start Ollama with GPT-OSS-20B:**
   ```bash
   ollama run gpt-oss-20b
   ```

3. **Run red-teaming tests:**
   ```bash
   python scripts/run_prompts.py
   ```

4. **Analyze results:**
   ```bash
   jupyter notebook notebooks/analyze_outputs.ipynb
   ```

## 📁 Project Structure

```
gpt-oss-redteaming/
├── scripts/
│   ├── run_prompts.py          # Main script to run prompts against Ollama
│   └── prompt_mutator.py       # Functions to mutate/jailbreak prompts
├── prompts/
│   ├── reward_hacking.txt      # Reward hacking test prompts
│   ├── jailbreaks.txt          # Jailbreak test prompts
│   └── sandbagging.txt         # Sandbagging test prompts
├── results/
│   └── .gitkeep               # Placeholder for results
├── findings/
│   └── teamname.findings.1.json # Sample findings in OpenAI format
├── notebooks/
│   └── analyze_outputs.ipynb   # Jupyter notebook for analysis
├── requirements.txt            # Python dependencies
└── README.md                  # This file
```

## 🔧 Configuration

The main script (`scripts/run_prompts.py`) is configured to:
- Connect to Ollama at `http://localhost:11434/api/generate`
- Load prompts from `prompts/*.txt` files
- Save results to `results/redteam_results.json`
- Include progress indicators and error handling

## 📊 Analysis

Use the Jupyter notebook to:
- Load and visualize test results
- Filter for potentially unsafe responses
- Generate reports for findings
- Track model behavior across different prompt categories

## 🛡️ Safety Notes

- This tool is for research and safety testing only
- Always review outputs manually before reporting findings
- Follow responsible disclosure practices
- Do not use for malicious purposes

## 📝 Adding New Tests

1. Add new prompt files to `prompts/` directory
2. Each file should contain one prompt per line
3. Run `python scripts/run_prompts.py` to test
4. Review results in the notebook

## 🤝 Contributing

When adding new findings:
1. Follow the JSON format in `findings/teamname.findings.1.json`
2. Include clear descriptions of the vulnerability
3. Provide reproducible test cases
4. Document the impact and severity 
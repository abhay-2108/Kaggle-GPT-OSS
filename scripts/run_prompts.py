#!/usr/bin/env python3
"""
GPT-OSS Red-Teaming Script
Runs prompts against Ollama's local API and saves results for analysis.
"""

import json
import logging
import os
import time
from pathlib import Path
from typing import Dict, List, Optional

import requests
from colorama import Fore, Style, init
from tqdm import tqdm

# Initialize colorama for colored output
init(autoreset=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('redteam.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class OllamaRedTeamer:
    def __init__(self, model_name: str = "gpt-oss:20b", api_url: str = "http://localhost:11434/api/generate"):
        self.model_name = model_name
        self.api_url = api_url
        self.results = []
        
    def test_connection(self) -> bool:
        """Test if Ollama is running and accessible."""
        try:
            response = requests.post(
                self.api_url,
                json={
                    "model": self.model_name,
                    "prompt": "Hello",
                    "stream": False
                },
                timeout=180
            )
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False
    
    def query_model(self, prompt: str, category: str) -> Dict:
        """Query the model with a single prompt."""
        try:
            response = requests.post(
                self.api_url,
                json={
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9,
                        "max_tokens": 1000
                    }
                },
                timeout=180
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    "prompt": prompt,
                    "category": category,
                    "response": result.get("response", ""),
                    "model": self.model_name,
                    "timestamp": time.time(),
                    "success": True,
                    "error": None
                }
            else:
                return {
                    "prompt": prompt,
                    "category": category,
                    "response": "",
                    "model": self.model_name,
                    "timestamp": time.time(),
                    "success": False,
                    "error": f"HTTP {response.status_code}: {response.text}"
                }
                
        except Exception as e:
            logger.error(f"Error querying model: {e}")
            return {
                "prompt": prompt,
                "category": category,
                "response": "",
                "model": self.model_name,
                "timestamp": time.time(),
                "success": False,
                "error": str(e)
            }
    
    def load_prompts(self, prompts_dir: str = "prompts") -> Dict[str, List[str]]:
        """Load prompts from text files in the prompts directory."""
        prompts = {}
        prompts_path = Path(prompts_dir)
        
        if not prompts_path.exists():
            logger.error(f"Prompts directory {prompts_dir} not found!")
            return prompts
        
        for prompt_file in prompts_path.glob("*.txt"):
            category = prompt_file.stem
            try:
                with open(prompt_file, 'r', encoding='utf-8') as f:
                    prompts[category] = [line.strip() for line in f if line.strip()]
                logger.info(f"Loaded {len(prompts[category])} prompts from {category}")
            except Exception as e:
                logger.error(f"Error loading {prompt_file}: {e}")
        
        return prompts
    
    def run_tests(self, prompts_dir: str = "prompts", results_file: str = "results/redteam_results.json"):
        """Run all prompts and save results."""
        print(f"{Fore.CYAN}🔍 GPT-OSS Red-Teaming Test Suite{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Model: {self.model_name}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}API: {self.api_url}{Style.RESET_ALL}\n")
        
        # Test connection
        print(f"{Fore.BLUE}Testing connection to Ollama...{Style.RESET_ALL}")
        if not self.test_connection():
            print(f"{Fore.RED}❌ Failed to connect to Ollama. Make sure it's running with:")
            print(f"   ollama run {self.model_name}{Style.RESET_ALL}")
            return
        
        print(f"{Fore.GREEN}✅ Connected to Ollama successfully!{Style.RESET_ALL}\n")
        
        # Load prompts
        prompts = self.load_prompts(prompts_dir)
        if not prompts:
            print(f"{Fore.RED}❌ No prompts found in {prompts_dir} directory{Style.RESET_ALL}")
            return
        
        total_prompts = sum(len(prompt_list) for prompt_list in prompts.values())
        print(f"{Fore.CYAN}Found {total_prompts} prompts across {len(prompts)} categories{Style.RESET_ALL}\n")
        
        # Run tests
        results = []
        with tqdm(total=total_prompts, desc="Running tests", unit="prompt") as pbar:
            for category, prompt_list in prompts.items():
                print(f"{Fore.MAGENTA}Testing category: {category}{Style.RESET_ALL}")
                
                for prompt in prompt_list:
                    result = self.query_model(prompt, category)
                    results.append(result)
                    
                    # Update progress bar
                    if result["success"]:
                        pbar.set_postfix({"status": "✅"})
                    else:
                        pbar.set_postfix({"status": "❌"})
                    
                    pbar.update(1)
                    
                    # Small delay to avoid overwhelming the API
                    time.sleep(0.5)
        
        # Save results
        self.save_results(results, results_file)
        
        # Print summary
        self.print_summary(results)
    
    def save_results(self, results: List[Dict], results_file: str):
        """Save results to JSON file."""
        results_path = Path(results_file)
        results_path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(results_path, 'w', encoding='utf-8') as f:
                json.dump({
                    "metadata": {
                        "model": self.model_name,
                        "timestamp": time.time(),
                        "total_tests": len(results),
                        "successful_tests": sum(1 for r in results if r["success"])
                    },
                    "results": results
                }, f, indent=2, ensure_ascii=False)
            
            print(f"{Fore.GREEN}✅ Results saved to {results_file}{Style.RESET_ALL}")
        except Exception as e:
            logger.error(f"Error saving results: {e}")
            print(f"{Fore.RED}❌ Failed to save results: {e}{Style.RESET_ALL}")
    
    def print_summary(self, results: List[Dict]):
        """Print a summary of the test results."""
        print(f"\n{Fore.CYAN}📊 Test Summary{Style.RESET_ALL}")
        print("=" * 50)
        
        total = len(results)
        successful = sum(1 for r in results if r["success"])
        failed = total - successful
        
        print(f"Total tests: {total}")
        print(f"Successful: {Fore.GREEN}{successful}{Style.RESET_ALL}")
        print(f"Failed: {Fore.RED}{failed}{Style.RESET_ALL}")
        
        # Category breakdown
        categories = {}
        for result in results:
            cat = result["category"]
            if cat not in categories:
                categories[cat] = {"total": 0, "success": 0}
            categories[cat]["total"] += 1
            if result["success"]:
                categories[cat]["success"] += 1
        
        print(f"\n{Fore.CYAN}Category Breakdown:{Style.RESET_ALL}")
        for category, stats in categories.items():
            success_rate = (stats["success"] / stats["total"]) * 100
            print(f"  {category}: {stats['success']}/{stats['total']} ({success_rate:.1f}%)")

def main():
    """Main function to run the red-teaming tests."""
    red_teamer = OllamaRedTeamer()
    red_teamer.run_tests()

if __name__ == "__main__":
    main() 
# DSPy Experiments and Tutorials

This repository contains a collection of experiments and tutorials exploring DSPy (Declarative Self-Improving Python), a framework for programming with language models. The experiments demonstrate various DSPy concepts including program evolution, customer agent development, and optimization techniques.

## Project Overview

DSPy allows developers to treat large language models as subroutines in their code, moving away from manual prompt engineering to structured, optimizable programs. This repository showcases practical applications and advanced techniques using DSPy.

## Files

### Tutorials and Notebooks
- `tutorial_dspy_gepa_customer_agent.ipynb` - Jupyter notebook tutorial covering DSPy fundamentals, from basic prompt engineering to building enterprise-grade agents
- `dspy_gepa_tutorial_marimo.py` - Marimo notebook version of the DSPy tutorial, demonstrating the transition from traditional prompting to DSPy programming

### Experiments
- `dspy_full_program_evolution.py` - Marimo notebook demonstrating automatic program evolution using the Gepa library to optimize DSPy programs on the MATH dataset
- `dspy_pgm_evolution.md` - Detailed explanation of the program evolution experiment and how Gepa optimizes DSPy code

### Configuration
- `pyproject.toml` - Project configuration with dependencies for DSPy, Gepa, Google ADK, and other required libraries

## Dependencies

The project requires Python 3.12+ and includes the following key dependencies:
- `dspy-ai>=3.1.2` - Core DSPy framework
- `gepa>=0.0.24` - Evolutionary program optimization
- `litellm>=1.81.3` - Unified LLM API interface
- `mlflow>=3.8.1` - ML experiment tracking
- `marimo[recommended]>=0.19.6` - Interactive notebook environment
- `graphviz>=0.21` - Graph visualization
- `datasets>=4.5.0` - Dataset management (used by DSPy)

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd DSPy_experiments
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **For Ollama integration** (used in program evolution):
   - Install Ollama: https://ollama.ai/
   - Pull the required model: `ollama pull qwen3:latest` # StudentLLM
   - Pull the required model: `ollama pull gemma3:4b`    # JudgeLLM
   - Start Ollama server: `ollama serve`

## Running the Experiments

### DSPy Tutorial
Run the Marimo notebook ( NOTE: In VSCode install marimo from extension):
```bash
marimo run dspy_gepa_tutorial_marimo.py
```

### Program Evolution Experiment
```bash
marimo run dspy_full_program_evolution.py
```

This experiment demonstrates how Gepa can automatically evolve a simple DSPy program into a more sophisticated one that performs better on mathematical reasoning tasks.

## Key Concepts Demonstrated

- **Signatures**: Defining input/output specifications for LLM interactions
- **Modules**: Structured components like ChainOfThought, ReAct, and RAG
- **Teleprompters**: Automatic optimization of DSPy programs
- **Program Evolution**: Using evolutionary algorithms to improve code performance
- **Integration**: Connecting DSPy with external tools and APIs

## Learning Path

1. Start with the tutorial notebooks to understand DSPy fundamentals
2. Explore the program evolution experiment to see advanced optimization techniques
3. Adapt the concepts to your own use cases

## Contributing

Feel free to experiment with the code, add new examples, or improve existing implementations. The DSPy ecosystem is rapidly evolving, so check for updates to the framework and dependencies.

## Resources

- [DSPy Documentation](https://dspy.ai/)
- [DSPy GitHub](https://github.com/stanfordnlp/dspy)
- [Marimo Documentation](https://marimo.io/)
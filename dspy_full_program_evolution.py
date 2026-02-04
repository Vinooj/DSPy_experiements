import marimo

__generated_with = "0.19.7"
app = marimo.App()


@app.cell
def _():

    import os
    import dspy
    return (dspy,)


@app.cell
def _(dspy):
    student_lm = dspy.LM('ollama/qwen3:latest', api_base='http://localhost:11434', model_type='chat')

    # dspy.settings.configure acts like a global config.
    # Any DSPy module we create after this line will use 'student_lm' by default.
    dspy.settings.configure(lm=student_lm)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Load MATH dataset
    - The MATH dataset is a popular benchmark containing challenging mathematics problems. The MATH dataset is categorized into different subjects (e.g., algebra, geometry, counting).
    ```python
        # This argument filters the data to only include algebra problems.
        dataset = MATH(subset="algebra")
    ```
    - Upon initialization, the dataset object automatically downloads (if necessary) and splits the data into training (train), development (dev), and testing (test) lists.
    """)
    return


@app.cell
def _():
    import random

    from dspy.datasets import MATH

    dataset = MATH(subset="algebra")

    # Shuffle the train and dev sets
    random.Random(0).shuffle(dataset.train)
    random.Random(0).shuffle(dataset.dev)

    print(len(dataset.train), len(dataset.dev), len(dataset.test))
    return (dataset,)


@app.cell
def _(mo):
    mo.md(r"""
    Let's inspect an example from the training set.
    """)
    return


@app.cell
def _(dataset):
    example = dataset.train[0]
    print("Question:", example.question)
    print("Answer:", example.answer)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Question: **The doctor has told Cal O'Ree that during his ten weeks of working out at the gym, he can expect each week's weight loss to be \%$ of his weight at the end of the previous week. His weight at the beginning of the workouts is $244$ pounds. How many pounds does he expect to weigh at the end of the ten weeks? Express your answer to the nearest whole number.**

    Answer: 221

    Let's define a simple DSPy program to solve this task.

    Unlike dspy.GEPA that can take an instantiated DSPy module as input, here, we want to evolve the full DSPy program. Hence, a candidate here is the source code as string. The seed program does not need to be sophisticated, it just needs to demonstrate what the expected input/output interface is, and possibly the available tools. You can also include any additional information about the environment as a comment.
    """)
    return


@app.cell
def _():
    program_src = """import dspy
    program = dspy.ChainOfThought("question -> answer")"""
    return (program_src,)


@app.cell
def _(mo):
    mo.md(r"""
    GEPA interfaces with external frameworks through an adapter.
    In this case, we integrate a GEPA dspy_full_program_adapter that extends the DspyAdapter to work with the DSPy framework.
    - The DspyAdapter class acts as the bridge between the GEPA optimizer and your DSPy code. This specific adapter is designed to handle entire DSPy pipelines (programs).

    - The DspyAdapter acts as a bridge between gepa and dspy. It takes a program's source code from gepa, compiles and runs it using DSPy, and then passes the results to the metric_fn for evaluation. It's the glue that allows gepa to work with and optimize DSPy programs.
    """)
    return


@app.cell
def _():
    from gepa.adapters.dspy_full_program_adapter.full_program_adapter import DspyAdapter
    return (DspyAdapter,)


@app.cell
def _(mo):
    mo.md(r"""
    Define a reward function.
    """)
    return


@app.cell
def _(dataset, dspy):
    def metric_fn(example, pred, trace=None):
        # 1. Calculate the numerical score (The "Reward")
        # This likely returns True/False (1.0/0.0) or a float.
        score   = dataset.metric(example, pred)

        # 2. Generate Textual Feedback (The "Critique")
        if score:
            # If the model got it right, confirm it.
            feedback_text = f"The provided answer '{pred.answer}' is correct."
        else:
            print(f"DEBUG: example.reasoning = {example.reasoning!r}")
            # If the model got it wrong, explain WHY.
            # It provides the correct answer and the reasoning (Chain of Thought) from the ground truth.
            feedback_text = f"The provided answer '{pred.answer}' is incorrect. The correct answer is '{example.answer}'. Here's the step by step solution:\n{example.reasoning.replace('\\', '\\\\')}"

        # 3. Return a Rich Signal
        # Instead of just returning 'score', it returns a bundle.
        return dspy.Prediction(score=score, feedback=feedback_text) 
    return (metric_fn,)


@app.cell
def _(DspyAdapter, dspy, metric_fn):
    reflection_lm = dspy.LM(model="openai/gpt-4.1", max_tokens=32000)  # temperature=1
    adapter = DspyAdapter(
        task_lm=dspy.LM(model="openai/gpt-4.1-nano", max_tokens=32000),
        metric_fn=metric_fn,
        num_threads=5,
        reflection_lm=lambda x: reflection_lm(x)[0],
    )
    return adapter, reflection_lm


@app.cell
def _(adapter, dataset, program_src):
    o = adapter.evaluate(dataset.test, {"program": program_src})
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let's launch the GEPA optimization.
    """)
    return


@app.cell
def _(adapter, dataset, program_src, reflection_lm):
    from gepa import optimize

    g_o = optimize(
        seed_candidate={"program": program_src},
        trainset=dataset.train,
        valset=dataset.dev[:200],
        adapter=adapter,
        reflection_lm=lambda x: reflection_lm(x)[0],
        max_metric_calls=2000,
        display_progress_bar=True,
    )
    return (g_o,)


@app.cell
def _(g_o):
    print(g_o.best_candidate["program"])
    return


@app.cell
def _(adapter, dataset, g_o):
    _ = adapter.evaluate(dataset.test, g_o.best_candidate)
    return


if __name__ == "__main__":
    app.run()

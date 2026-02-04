import marimo

__generated_with = "0.19.7"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # Mastering DSPy: The "Hello World" to Enterprise Agent Journey
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Programming with LLMs, not Prompting them.

    Welcome to **DSPy (Declarative Self-Improving Python)**. If you are a Python developer, you are likely used to writing deterministic code. Working with LLMs often feels messy—stringing together "prompts", hoping the model follows instructions, and manually tweaking text when it fails.

    **DSPy changes this.** It treats LLMs as **Subroutines** within your code.

    *   **Don't write Prompts, write Signatures:** Define *what* you want (Inputs -> Outputs), like a type signature.
    *   **Don't write Logic in text, write Modules:** Structure your flow (Chain of Thought, ReAct, RAG) in Python classes.
    *   **Don't manually tweak, Optimize:** Use "Teleprompters" (Optimizers) to compile your code into high-performing prompts automatically.

    ### The Paradigm Shift: Before vs. After

    To really visualize the difference, let's look at the "Old Way" of prompt engineering versus the "DSPy Way".
    """)
    return


@app.cell
def _():
    import dspy
    import os
    return (dspy,)


@app.function
# ------------------------------------------------------------------
# THE OLD WAY: "String Soup" Engineering
# ------------------------------------------------------------------
# You manually build strings, manage API calls, and parse messy outputs.
# Result: Brittle, hard to maintain, and full of magic strings.
def analyze_sentiment_old(sText):
    # 1. We manually build a giant prompt string
    prompt = f"""
    You are a sentiment analyzer.
    Analyze the following customer text: '{sText}'
    Return ONLY one word: Positive, Negative, or Neutral.
    Do not add any explanation.
    """

    # 2. We call the API (pseudo-code)
    # response = openai.chat.completions.create(model="gpt-4", messages=[...])

    # 3. We pray the model followed instructions and manually parse string
    # return response.choices[0].message.content.strip().replace(".", "")
    pass


@app.cell
def _(dspy):
    # 1. We define a CLASS (The Contract)
    # We describe the inputs and outputs, like a Function Signature.
    class Sentiment(dspy.Signature):
        """Analyze the emotional tone of the text."""
        text = dspy.InputField()
        sentiment = dspy.OutputField(desc="Positive, Negative, or Neutral")

    # 2. We use a MODULE to run it
    # DSPy handles the prompt creation, API call, and Parsing for us.
    program = dspy.Predict(Sentiment)
    # result = program(text="I love using DSPy!")
    # print(result.sentiment) # -> "Positive"
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## DSPy Modules
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ![DSPy modules](DspyModules.png)


    ---
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### The Journey
    We will now build a **Customer Support Agent** from scratch, covering:
    1.  **Level 1 (Fundamentals):** Signatures & Modules (The "Hello World" phase).
    2.  **Level 2 (Logic & Tools):** Adding Logic chains and Python Tools (Database lookups).
    3.  **Level 3 (Optimization):** Using **GEPA/COPRO** to mathematically optimize our agent's empathy using a "Judge" LLM and MLflow.
    4.  **Level 4 (Production):** Deploying the optimized result to Google ADK.
    """)
    return


@app.cell
def _(dspy):
    # STUDENT: Smaller, faster. Will be deployed to production.
    # We use qwen2.5 as it is robust and prevents prompt-echoing issues seen with smaller models.
    student_lm = dspy.LM('ollama/qwen3:latest', api_base='http://localhost:11434', model_type='chat')

    # dspy.settings.configure acts like a global config.
    # Any DSPy module we create after this line will use 'student_lm' by default.
    dspy.settings.configure(lm=student_lm)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### 1. Setup: Configure MLFlow related config
    """)
    return


@app.cell
def _():
    # --- GLOBAL MLFLOW CONFIGURATION ---
    # Centralizing all tracking setup in one place.
    import mlflow

    # 1. Connect to local MLflow server
    mlflow.set_tracking_uri("http://127.0.0.1:5000")

    # 3. Enable Autologging (Captures DSPy traces automatically)
    mlflow.dspy.autolog()

    print("✅ MLflow configured globally for this notebook.")
    return (mlflow,)


@app.cell
def _(mo):
    mo.md(r"""
    ### 2. Signatures: The Interface Contract

    **Concept:** A `Signature` is the DSPy equivalent of a function header (or Type Hint).
    *   **Python:** `def process(email: str) -> str: ...`
    *   **DSPy:** `class Process(dspy.Signature): email = InputField(); response = OutputField()`

    You define **Inputs** and **Outputs**. DSPy handles the translation of this class into a prompt that the LLM understands.

    **Why?** It decouples your code from the specific wording of a prompt. You can change the model or the optimizer without rewriting your logic.
    """)
    return


@app.cell
def _(dspy):
    # This class defines strictly WHAT we want. We want a 'response' given a 'customer_input'.
    # The docstring "Respond to a customer..." is actually important! DSPy uses it as the initial system instruction.
    class Greeter(dspy.Signature):
        """Respond to a customer greeting politely."""

        # InputField: Variables we will pass IN at runtime.
        customer_input = dspy.InputField(desc="The raw message from the user.")

        # OutputField: Content we expect the LLM to generate.
        response = dspy.OutputField(desc="A polite, helpful reply.")

        # Note: If you wany to return JSON use the JSONAdapter. 
        # This will force the LLM to return JSON. 
        # adapter = JSONAdapter(model=...) 
    return (Greeter,)


@app.cell
def _(mo):
    mo.md(r"""
    ### 3. The Basic Module:

    A **Signature** by itself (defined above) does nothing. It's just a definition, like a blueprint.
    To actually run it, we need a **Module**.

    The generic module is `dspy.Predict`.
    *   **Role:** It takes your Signature and creates a callable function.
    *   **Action:** It runs the prompt **Directly**. Input -> LLM -> Output.

    Think of this as the "standard" way you use an LLM API.
    """)
    return


@app.cell
def _(Greeter, dspy):
    # We wrap the 'Greeter' signature in the 'Predict' module.
    # The 'bot' object is now a callable function.
    bot = dspy.Predict(Greeter)

    # Call it like a normal python function!
    resp1 = bot(customer_input="Hi, I need help with my bill.")

    # Access the output result via dot notation.
    print(f"Agent Response: {resp1.response}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### 4. Modules: Adding Logic (`ChainOfThought`)

    **Concept:** `Predict` is fast, but sometimes "dumb". It answers immediately without thinking.

    In DSPy, if we want the model to **Reason** before it answers, we simply switch the Module.
    We use `dspy.ChainOfThought` instead of `dspy.Predict`.

    *   **What it does:** It intercepts your Signature and automatically adds a `reasoning` Output Field before your final answer.
    *   **Why?** This forces the LLM to "think step by step", which drastically improves performance on complex tasks.
    """)
    return


@app.cell
def _(dspy):
    # We define a more complex signature here. We want the agent to detect EMOTION first.
    class EmpathyResponder(dspy.Signature):
        """Analyze emotion and respond appropriately."""
        customer_input = dspy.InputField()
        emotion = dspy.OutputField(desc="Emotional state: Angry, Happy, Neutral")
        response = dspy.OutputField()

    # By using ChainOfThought, DSPy automatically adds a hidden field named 'reasoning'.
    # The Prompt becomes: 
    #   input -> reasoning -> emotion -> response
    # Note: We pass the Class, not an instance.
    logic_bot = dspy.ChainOfThought(EmpathyResponder)

    resp2 = logic_bot(customer_input="Your service is terrible! I've been waiting for hours!")

    # Notice we can access 'res.reasoning' even though we didn't define it in the Signature.
    print(f"Thought Trace: {resp2.reasoning}")
    print(f"Detected Emotion: {resp2.emotion}")
    print(f"Final Response: {resp2.response}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### 5. Custom Modules: Mixing Python & AI (Tool Use)

    **Concept:** Real apps aren't just one prompt. They are pipelines: `User Input -> Look up User in DB -> Format Data -> Feed to LLM -> Response`.

    In DSPy, we define this pipeline by subclassing `dspy.Module` and implementing a `forward` method (similar to PyTorch).

    **Goal:** Build an agent that looks up the user's name from a database (Python function) and uses it.
    """)
    return


@app.cell
def _(dspy):
    # 1. THE TOOL (Standard Python)
    # This represents interacting with an external system (SQL, API, etc.)
    def customer_db_lookup(user_id):
        # Mock Database
        db = {"user_123": "Alice", "user_456": "Bob"}
        # 
        # Tools are deterministic functions. Here we just simulate a database lookup.
        # In a real system, this would be a SQL query or API call.
        # If the user_id is not found, we return a default value "Valued Customer".
        return db.get(user_id, "Valued Customer")

    # 2. DEFINE THE CUSTOM MODULE
    class PersonalSupportAgent(dspy.Module):
        def __init__(self):
            super().__init__()
            # 
            # We define the sub-modules we will use. Here, just one ChainOfThought predictor.
            # The signature expects 'customer_name' as an input.
            self.responder = dspy.ChainOfThought("customer_name, message -> response")

        # 
        # The 'forward' method defines the compute graph.
        # We can mix deterministic code (tools) and AI calls (self.responder).
        def forward(self, user_id, message):
            # Step A: Deterministic Tool Call
            name = customer_db_lookup(user_id)

            # Step B: AI Call (passing the tool output into the LLM context)
            result = self.responder(customer_name=name, message=message)
            return result

    # Usage
    agent = PersonalSupportAgent()
    res = agent(user_id="user_123", message="My order is late.")

    print(f"Response: {res.response}")
    # The LLM now knows to address 'Alice' because we injected it in forward().

    #Save the response for use in Part 3 to see the before and after reponse for the same input
    original_personal_support_agent_response = res.response
    return (
        PersonalSupportAgent,
        customer_db_lookup,
        original_personal_support_agent_response,
    )


@app.cell
def _(mo):
    mo.md(r"""
    ## Part 2: Optimization (GEPA )

    ### Setup: The "Model Client" (Student vs. Judge)

    In standard programming, you configure a database connection. In DSPy, you configure a **Language Model (LM)** connection.

    ### Why two models? The "Intern vs. Professor" Analogy
    DSPy architectures often use a "Teacher-Student" or "Judge-Student" setup.

    **1. The Student (The Intern)**
    *   **Role:** This is your actual application. It answers user queries in production.
    *   **Goal:** We want this model to be **Fast** and **Cheap** (e.g., Llama 3 8B, Qwen 2.5 7B).

    **2. The Judge (The Professor)**
    *   **Role:** This model is used ONLY during the optimization phase. It grades the student's answers (Metric) or rewrites the student's prompts (Optimizer).
    *   **Goal:** We want this model to be **Accurate**. Speed/Cost don't matter because it runs only once. (e.g., GPT-4o, Gemma 27B).

    **Q: Can the Student be a Large Model? (GPT-4 / Claude Opus)**

    **Answer: Yes.** Even if you use a Professor-level model as your student, separating the roles helps due to the **"Writer vs. Editor" problem**.

    *   **The Writer (Agent):** Is strictly focused on solving the user's problem. It might tunnel-vision or make "typos" in logic.
    *   **The Editor (Judge):** Is fed the *Answer* and the *Rules* separately. It has a "fresh pair of eyes" and catches errors the Writer missed.

    **Our Setup:** We will use `Qwen` as the fast student (Intern) and `Gemma` as the reasoning judge (Professor).

    ### 6. The Concept of "Compiling"

    In traditional coding, you manually rewrite code to make it faster.
    In DSPy, we use an **Optimizer** (Teleprompter) to rewrite the prompts for us.

    We will use **GEPA (Generative Pareto)**.
    *   **How it works:** It acts like an evolutionary algorithm. It proposes multiple versions of the System Prompt, tests them against a metric (validates with Judge LLM), keeps the best ones, and mutates them again.

    ### 7. The "Judge" (Metric)

    To optimize, we need to know what "Good" looks like.
    We will define a **Semantic Judge**: A function that asks *another* LLM to grade the output on Empathy (1-5).

    **Q: Do we need to "Train" the Judge?**

    **Answer: No.** This is because of the **"Professor Analogy"**.

    Imagine you hire a visiting Professor (GPT-4 / Gemma) to grade papers. You don't need to teach them *how* to read or reason. You just need to hand them a **Rubric**.

    *   **Large Models are Zero-Shot Reasoners.** They already represent "General Intelligence".
    *   **The Signature IS the Rubric.** When we define the `EmpathyJudge` Signature below, use the docstring to tell the Professor exactly what a "5/5" looks like.
    *   **The Process:** We use the Professor's pre-existing intelligence to grade the Intern (Student). We don't teach the Professor; the Professor teaches the Intern.
    """)
    return


@app.cell
def _(dspy):
    # dspy.LM is the new standard class for all models (OpenAI, Anthropic, Ollama, etc.)

    # STUDENT: Smaller, faster. Will be deployed to production.
    # We use qwen2.5 as it is robust and prevents prompt-echoing issues seen with smaller models.
    # student_lm = dspy.LM('ollama/qwen3:latest', api_base='http://localhost:11434', model_type='chat')

    # JUDGE: Larger, smarter. Used only for grading and optimizing.
    judge_lm = dspy.LM('ollama/gemma3:4b', api_base='http://localhost:11434', model_type='chat')
    return (judge_lm,)


@app.cell
def _(mo):
    mo.md(r"""
    ## THE GOLDEN SET (Training Data)
    """)
    return


@app.cell
def _(dspy):
    # 1. THE GOLDEN SET (Training Data)
    # This is the "Ground Truth". We are telling the optimizer:
    # "When a user is angry (Example 1), I expect a deeply apologetic response with a specific structure."
    # "When a user is happy (Example 2), I expect a warm thank you."
    training_set = [
        # Known Users (Alice/Bob) - Reduced to ~20% of total
        dspy.Example(user_id="user_123", message="I hate this product! It never works!", response="Hello Alice, I am truly sorry to hear about your frustration. Let's get this fixed.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Great job team!", response="Hello Bob, thank you so much for the kind words! We appreciate you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="I need a refund.", response="Hello Bob, I understand you are looking for a refund. I'd be happy to assist you with that process.").with_inputs('user_id', 'message'),

        # Unknown Users (Valued Customer)
        dspy.Example(user_id="user_777", message="Do you ship to Canada?", response="Hello Valued Customer, yes, we do ship to Canada! Standard shipping takes 5-7 business days.").with_inputs('user_id', 'message'),

        # Mixed Emotions/Scenarios
        dspy.Example(user_id="user_123", message="Can you speak to your manager?", response="Hello Alice, I can certainly connect you with a supervisor if you wish, but I would love a chance to resolve this for you first.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Do you have a discount code?", response="Hello Valued Customer, we actually have a 10% discount for new customers with code WELCOME10.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="The color is wrong.", response="Hello Alice, I apologize that you received the wrong color. We can exchange that for you right away.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="Is it waterproof?", response="Hello Valued Customer, this item is water-resistant but not fully waterproof.").with_inputs('user_id', 'message')
    ]

    # Validation Set (Extended to ~80% of data)
    validation_set = [
        dspy.Example(user_id="user_123", message="Where is my order?", response="Hello Alice, I can certainly check on your order status for you. One moment please.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Your website is down.", response="Hello Alice, I apologize for the inconvenience. Our technical team is aware and working on it.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="The item is broken.", response="Hello Valued Customer, I am so sorry to hear your item arrived damaged. We will send a replacement immediately.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="How do I reset my password?", response="Hello Valued Customer, you can reset your password by clicking 'Forgot Password' on the login page.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="I am so happy with the service!", response="Hello Alice, I am thrilled to hear you had a great experience! Thank you for sharing.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="This is unacceptable service.", response="Hello Bob, I sincerely apologize that our service did not meet your expectations. I want to make this right.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="What are your hours?", response="Hello Valued Customer, our support team is available 24/7 to assist you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="Is this vegan?", response="Hello Valued Customer, yes, this product is 100% vegan and cruelty-free.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Cancel my subscription.", response="Hello Alice, I can help you with your cancellation request, though we would be sad to see you go.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="I was double charged.", response="Hello Bob, that sounds frustrating. I will investigate your billing history immediately to correct this.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="My package is lost.", response="Hello Bob, I am very sorry to hear your package hasn't arrived. Let me track that for you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="I love the fast shipping!", response="Hello Valued Customer, that is great to hear! We try our best to get orders out quickly.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="It's too expensive.", response="Hello Alice, I understand pricing is a concern. We do offer a price match guarantee if that helps.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Stop emailing me.", response="Hello Bob, I have unsubscribed you from our mailing list. You will not receive further marketing emails.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="It broke after one day.", response="Hello Alice, that is definitely not the quality we strive for. I will sort out a refund or replacement for you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Best purchase ever!", response="Hello Bob, thank you! hearing that makes our day.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Where is my tracking number?", response="Hello Valued Customer, your tracking number was sent in the confirmation email, but I can resend it now.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="I want to return this.", response="Hello Alice, we have a 30-day return policy. I can generate a return label for you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Can I change my address?", response="Hello Bob, as long as the order hasn't shipped, I can update the address for you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="Do you have a physical store?", response="Hello Valued Customer, we are currently online-only, but we ship worldwide.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="The size doesn't fit.", response="Hello Valued Customer, no problem! You can exchange it for a different size for free.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="My account is locked.", response="Hello Alice, I can send a password reset link to your email to unlock your account.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Why was I charged tax?", response="Hello Bob, sales tax is applied based on the shipping destination's local laws.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Is this legit?", response="Hello Valued Customer, yes, we are a verified business with over 10,000 happy customers.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="How do I contact support?", response="Hello Alice, you are chatting with support right now! How can I help?").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Terrible experience.", response="Hello Bob, I am genuinely sorry you had a bad experience. Please tell me more so I can fix it.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="Do you offer gift cards?", response="Hello Valued Customer, yes, we offer digital gift cards starting at $10.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="When is the sale?", response="Hello Valued Customer, our next big sale starts on Friday!").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="I didn't receive a confirmation.", response="Hello Alice, I can check our system to see if the order went through and resend the email.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="Can I pay with PayPal?", response="Hello Bob, yes, we accept PayPal, Apple Pay, and all major credit cards.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Do you have a catalog?", response="Hello Valued Customer, you can view our full catalog on our website under 'Shop All'.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="You guys are the best.", response="Hello Alice, thank you for the compliment! We love our customers.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_456", message="I demand a supervisor.", response="Hello Bob, I will connect you with a supervisor immediately.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="What is the warranty?", response="Hello Valued Customer, all our products come with a 1-year limited warranty.").with_inputs('user_id', 'message')
    ]
    return training_set, validation_set


@app.cell
def _(mo):
    mo.md(r"""
    ### Baseline Evaluation
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Define Reward function
    """)
    return


@app.cell
def _(dspy, judge_lm):
    # This signature is for the JUDGE, not the agent.
    # The docstring acts as the "Rubric". We don't need to train it.
    class EmpathyJudge(dspy.Signature):
        """Rate the empathy and helpfulness of the response on a scale of 1-5.
        CRITERIA:
        5: Extremely empathetic, uses customer name, offers concrete solutions.
        1: Rude, ignores the problem, or acts like a robot.
        """
        user_query = dspy.InputField()
        agent_response = dspy.InputField()
        score = dspy.OutputField(desc="Integer 1-5")
        explanation = dspy.OutputField(desc="Why you gave this score.")

    # THE METRIC FUNCTION
    # This is the callback the Optimizer will use to grade every attempt.
    def metric_empathy(example, pred, trace=None):
        # 1. Instantiate the Judge predictor
        judge = dspy.Predict(EmpathyJudge)

        # 2. Context Manager: Switch to the 'judge_lm' (Gemma) for this specific call
        with dspy.context(lm=judge_lm):
            eval = judge(user_query=example.message, agent_response=pred.response)

        # 3. Parse and Normalize the score (return 0.0 to 1.0)
        try:
            return int(eval.score) / 5.0
        except:
            return 0
    return (metric_empathy,)


@app.cell
def _(mo):
    mo.md(r"""
    ### Run evaluation
    """)
    return


@app.cell
def _(PersonalSupportAgent, metric_empathy, validation_set):
    from dspy.evaluate import Evaluate

    def simple_metric(example, prediction, trace=None):
        score = metric_empathy(example, prediction, trace)
        return score


    # Setup the evaluator
    evaluate = Evaluate(
        devset=validation_set, 
        metric=simple_metric, 
        num_threads=16, 
        display_progress=True, 
        display_table=5
    )

    # Calculate baseline score
    baseline_score = evaluate(PersonalSupportAgent()) # Fix: Initialize the agent
    print(f"Baseline Performance: {baseline_score}%")
    return Evaluate, evaluate


@app.cell
def _(mo):
    mo.md(r"""
    ## 8. Running the Optimization Loop

    This is the most critical part of the tutorial. We are about to **Train** our agent.

    ### Why are we training? Didn't we already write the code?
    In standard programming, you write code once, and it works. In AI, your first draft (Section 5) is just a "Zero-Shot" baseline.

    **The Problem:**
    Our `PersonalSupportAgent` knows **WHAT** to do (inputs/outputs), but it doesn't really know **HOW** to be empathetic or compliant with your specific company tone. It's just guessing based on general training.

    **The Solution (Optimization):**
    Instead of manually editing the `Signature` docstring (Prompt Engineering), we give DSPy a **Golden Set** of examples.

    ### What is a "Golden Set"?
    It's a small dataset (10-50 examples) of:
    1.  **Input:** What the user said (`I hate this!`).
    2.  **Ideal Output:** What the PERFECT agent response looks like (`I am truly sorry...`).

    **What DSPy does with this:**
    It will run your agent against these inputs, see where it fails (using the Judge), and **Rewrite the System Prompt** until the agent produces answers that look like your Golden Set.

    **IMPORTANT: Think of this as a reverse engineering process, where the agent is learning to GENERATE the desired prompt from the training data set.**
    """)
    return


@app.cell
def _(
    PersonalSupportAgent,
    judge_lm,
    metric_empathy,
    mlflow,
    training_set,
    validation_set,
):
    from dspy.teleprompt import COPRO, GEPA
    import litellm
    litellm.drop_params = True # INSTRUCTOR NOTE: Required for Ollama (it doesn't support the 'n' parameter)


    # Enable autologging to capture DSPy traces in MLflow
    # This is crucial for seeing the "Input -> Reason -> Output" flows in the UI.
    # mlflow.dspy.autolog() # DISABLED: Causing threading issues in notebooks. We will enable it for inference only.
    mlflow.dspy.autolog(
        log_traces=True,              # Log inference traces
        log_traces_from_compile=True, # Log traces during optimization (Crucial for GEPA)
        log_compiles=True,            # Log optimization progress
        log_evals=True                # Log evaluation results
    )


    def mlflow_metric_wrapper(example, pred, trace=None, pred_name=None, pred_trace=None):
        score = metric_empathy(example, pred, trace)
        return score

    # 3. EXECUTE OPTIMIZATION

    # CRITICAL FIX: Disable autologging during optimization to prevent 'NonRecordingSpan' errors.
    # mlflow.dspy.autolog(disable=True)

    with mlflow.start_run():
        # INSTRUCTOR NOTE: 
        # We use GEPA (Generative Evolutionary Prompt Adjustment)
        # auto="light" is a preset for quick experimentation (approx 10-20 calls)
        optimizer = GEPA(
            metric=mlflow_metric_wrapper, 
            max_metric_calls=100,  # Strict cap. We can also set it to auto="light" for quick experimentation
            num_threads=16,        # Important for notebook/Marimo stability
            track_stats=True,
            use_merge=False,
            reflection_lm=judge_lm
        )

        print("Start Optimization Loop... (This evolves the instruction)")

        # optimizer.compile() executes the optimization algorithm (GEPA).
        # - PersonalSupportAgent(): The DSPy module/program whose instructions we want to refine.
        # - trainset: The golden set of examples used to evaluate candidate prompts.
        # - valset: The validation set used to score the candidate prompts.
        optimized_agent = optimizer.compile(PersonalSupportAgent(), trainset=training_set, valset=validation_set)

        # EXTRACT THE WINNING PROMPT
        # We dig into the compiled object to find the instruction string that won.
        final_instruction = optimized_agent.responder.predictors()[0].signature.instructions
        print("Final Instruction:-", final_instruction)

        mlflow.log_param("final_instruction", final_instruction)
        print("Optimization Complete.")
    return GEPA, final_instruction, optimized_agent


@app.cell
def _(mo):
    mo.md(r"""
    ### Let's take a look at the optimized prompts
    """)
    return


@app.cell
def _(optimized_agent):
    for name, pred in optimized_agent.named_predictors():
        print("================================")
        print(f"Predictor: {name}")
        print("================================")
        print("Prompt:")
        print(pred.signature.instructions)
        print("*********************************")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Now, let's evaluate the optimized program
    """)
    return


@app.cell
def _(evaluate, optimized_agent):
    evaluate(optimized_agent)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Note: GEPA was able to optimize qwen3.latest model's performance from 85.9% score to 92.35%.**
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Grapgviz diagram showing Training set performance
    """)
    return


@app.cell
def _(optimized_agent):
    import graphviz 

    def dag_to_dot(parent_program_for_candidate, dominator_program_ids, best_program_idx, full_eval_scores):
        dot_lines = [
            "digraph G {",
            "    node [style=filled, shape=circle, fontsize=50];"
        ]
        n = len(parent_program_for_candidate)
        # Set up nodes with colors and scores in labels
        for idx in range(n):
            score = full_eval_scores[idx]
            label = f"{idx}\\n({score:.2f})"
            if idx == best_program_idx:
                dot_lines.append(f'    {idx} [label="{label}", fillcolor=cyan, fontcolor=black];')
            elif idx in dominator_program_ids:
                dot_lines.append(f'    {idx} [label="{label}", fillcolor=orange, fontcolor=black];')
            else:
                dot_lines.append(f'    {idx} [label="{label}"];')

        # Set up edges
        for child, parents in enumerate(parent_program_for_candidate):
            for parent in parents:
                if parent is not None:
                    dot_lines.append(f'    {parent} -> {child};')

        dot_lines.append("}")
        return "\n".join(dot_lines)

    from gepa.gepa_utils import find_dominator_programs
    pareto_front_programs = find_dominator_programs(optimized_agent.detailed_results.per_val_instance_best_candidates, optimized_agent.detailed_results.val_aggregate_scores)

    dot_source = dag_to_dot(
        optimized_agent.detailed_results.parents,
        pareto_front_programs,
        optimized_agent.detailed_results.best_idx,
        optimized_agent.detailed_results.val_aggregate_scores
    )

    graphviz.Source(dot_source)
    return dag_to_dot, find_dominator_programs, graphviz


@app.cell
def _(mo):
    mo.md(r"""
    ## Part 3: Implementation (DSPy vs Google ADK)

    Now that we have the **Optimized Prompt** (`final_instruction`), how do we use it?

    You have two choices:
    1.  **DSPy Native:** Keep using the DSPy module in python.
    2.  **Export to ADK:** Take the string prompt and use it in your Google ADK `LlmAgent`.
    """)
    return


@app.cell
def _(
    final_instruction,
    mlflow,
    optimized_agent,
    original_personal_support_agent_response,
):
    print("--- METHOD A: DSPy Implementation ---")

    # 2. End any dangling runs from previous cells
    mlflow.end_run() 


    # 4. Enable Autologging for this session

    print("Using the compiled 'optimized_agent' object directly.")
    #print(f"Optimized System Prompt:\n{final_instruction}\n")

    # 5. Define a wrapper with tracing enabled (Pattern from test.ipynb)
    @mlflow.trace
    def call_dspy_agent(user_id, message):
        return optimized_agent(user_id=user_id, message=message)

    # 6. Run the function to generate a trace.My billing is wrong
    res_dspy = call_dspy_agent(user_id="user_456", message="My order is late.")

    print(f"DSPy Response after Optimization: {res_dspy.response}")
    print("\n")
    # Check if we have the original saved, otherwise handle gracefully
    try:
        print(f"Original Response before Optimization: {original_personal_support_agent_response}")
    except NameError:
        print("Original response not saved in memory (did you run Section 5?).")

    print("\n✅ Trace should now be visible in MLflow under experiment 'DSPy_Customer_Agent_Opt'.")


    print("\n--- METHOD B: Google ADK Implementation ---")
    print("Copying the string prompt into a Google ADK LlmAgent definition.")

    # INSTRUCTOR NOTE:
    # We strictly use triple quotes here to avoid python string syntax errors when printing code.
    code_template = """
    from google.adk.agents import LlmAgent

    # The 'instruction' argument takes the string we evolved in DSPy
    adk_agent = LlmAgent(
        name='Customer', 
        instruction='''{instruction}''', 
        model=...
    )
    """
    print(code_template.format(instruction=final_instruction))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Part 4: Enterprise Grade Use Case (RAG + Tools + GEPA)

    ### Deep Dive: Understanding GEPA & The Judge

    Before we run the final complex optimization, let's understand exactly *why* GEPA (Generative Evolutionary Prompt Adjustment, often implemented via COPRO in DSPy) is so powerful for enterprise use cases.

    #### 1. How does GEPA/COPRO work?
    It works on the principle of **Gradient-Free Optimization**.
    Since we cannot compute numerical gradients (backpropagation) through a black-box LLM API to update neural weights, **we optimize the prompt text instead**.

    *   **Step A (Proposal):** The optimizer (Meta-Teacher) looks at your current prompt and the mistakes your agent made on the training set. It then "proposes" a new instruction. Example: *"I see the agent forgot to check the policy tier. I will rewrite the prompt to say 'ALWAYS check tier first'."*
    *   **Step B (Evaluation):** It runs the agent with this new prompt against your Golden Set.
    *   **Step C (Selection):** If the Metric Score improves, it keeps the new prompt. If not, it discards it.
    *   **Step D (Evolution):** It repeats this for multiple rounds (Depth), refining the instruction further each time.

    #### 2. The Role of the Judge LLM
    The **Judge** is your "Loss Function".
    In traditional ML, you have `MSE` or `CrossEntropy`. In Agentic AI, your loss function is usually "Did the agent follow the company policy?".
    Since this is a semantic question, we use a second LLM (the Judge) to answer it.

    *   **The Student (Agent):** Tries to answer the user. (e.g., Qwen 3)
    *   **The Judge (Metric):** Reads the Student's answer and the Policy, and outputs a score (0.0 or 1.0). (e.g., Gemma 3 or GPT-4)

    #### 3. Requirements for Success

    ##### Data Requirements
    Unlike Fine-Tuning which needs 1,000+ examples, DSPy optimization is highly efficient.
    *   **Minimum:** 10 high-quality "Golden" examples are often enough to see significant improvement.
    *   **Recommended:** 25-50 examples cover enough edge cases for a robust enterprise agent.

    #### Model Requirements
    *   **Student LLM:** Can be smaller/faster (e.g., 7B models). The optimization process helps it "punch above its weight" by giving it perfect instructions.
    *   **Judge LLM:** Should be capable of high-level reasoning. It doesn't need to be fast, but it must be *accurate*. For strict policy compliance, use a larger model or a highly specific prompt for the judge.

    ---
    """)
    return


@app.cell
def _(customer_db_lookup, dspy):
    # --- 1. DEFINE TOOLS ---
    # These simulate your backend microservices.
    def lookup_customer_tier(user_id):
        """Simulates CRM lookup. Returns: Gold, Silver, or Bronze."""
        return "Gold" if "123" in user_id else "Bronze"

    def rag_knowledge_base(query):
        """Simulates Vector DB Search for company policy."""
        if "refund" in query.lower():
            # The policy distinguishes by Tier.
            return "Policy: Gold members get instant refunds. Bronze members wait 5 days."
        return "Policy: Standard terms apply."

    # --- 2. DEFINE SIGNATURE ---
    # We ask the LLM to take the Context (Tier, Policy) and user Query, and produce a Final Answer.
    class EnterpriseResponse(dspy.Signature):
        """Synthesize a policy-compliant response based on customer tier.
        IMPORTANT: You must address the user by name if known (Alice/Bob) or "Valued Customer".
        CRITICAL: Never use placeholders like '[Customer Name]'. Replace them with the actual name or 'Valued Customer'.
        """
        customer_name = dspy.InputField(desc="Name of the customer.")
        customer_tier = dspy.InputField(desc="Gold/Silver/Bronze status from CRM.")
        policy_context = dspy.InputField(desc="Retrieved knowledge base content.")
        user_query = dspy.InputField()
        final_answer = dspy.OutputField(desc="A response that starts with a personalized greeting and is policy-compliant.")

    # --- 3. DEFINE COMPLEX MODULE ---
    class EnterpriseSupportModule(dspy.Module):
        def __init__(self):
            super().__init__()
            self.prog = dspy.ChainOfThought(EnterpriseResponse)

        def forward(self, user_id, message):
            # INSTRUCTOR NOTE: 
            # This represents the RAG pattern: Retrieve -> Augment -> Generate.

            # Step A: Retrieve (Execute Tools)
            name = customer_db_lookup(user_id)
            tier = lookup_customer_tier(user_id)
            kb_result = rag_knowledge_base(message)

            # Step B: Generate (Pass Context to LLM)
            return self.prog(customer_name=name, customer_tier=tier, policy_context=kb_result, user_query=message)      

    # --- 4. DEFINE FACTUALITY METRIC ---
    # We optimize specifically for Policy Compliance AND Personalization.
    def metric_factuality(example, pred, trace=None, pred_name=None, pred_trace=None):
        score = 1.0

        # 1. Check Policy Compliance (Hard Constraint)
        # Rule: If Gold + Refund, must mention 'instant'.
        if "Gold" in example.tier and "refund" in example.user_query.lower():
            if "instant" not in pred.final_answer.lower():
                return 0.0 # FAIL: Did not promise instant refund

        # 2. Check Personalization (Soft Constraint)
        # We define a helper to map user_id to expected name
        expected_name = "Valued Customer"
        if example.user_id == "user_123":
            expected_name = "Hello Alice"
        elif example.user_id == "user_456":
            expected_name = "Hello Bob"
        else:
            expected_name = "Hello Valued Customer"


        # If the expected name is NOT in the response, penalize.
        if expected_name not in pred.final_answer:
            # We deduct points but don't fail completely, so the optimizer 
            # learns to balance both, but policy is higher priority.
            score -= 0.75 

        return max(0.0, score)
    return EnterpriseSupportModule, metric_factuality


@app.cell
def _(mo):
    mo.md(r"""
    #### 4a. BASELINE EVALUATION (NO OPTIMIZATION) OF ENTERPRISE SUPPORT MODULE
    """)
    return


@app.cell
def _(EnterpriseSupportModule):
    # --- 4a. BASELINE EVALUATION (NO OPTIMIZATION) ---
    print("--- RUNNING BASELINE AGENT (Before Optimization) ---")

    # Instantiate the base module (it will pick up the new global LM)
    base_agent = EnterpriseSupportModule()

    # Test Input
    user_id = "user_123"
    message = "I want my money back for this broken item."

    # Call the base agent
    original_enterprise_response = base_agent(user_id=user_id, message=message)

    print(f"EnterpriseSupportModule Response (Base):\n")
    print(f"Reasoning: {original_enterprise_response.reasoning}")
    print(f"Final Answer: {original_enterprise_response.final_answer}")
    print("--------------------------------------------------\n")
    return message, original_enterprise_response, user_id


@app.cell
def _(mo):
    mo.md(r"""
    #### 4b. START GEPA OPTIMIZATION
    """)
    return


@app.cell
def _(
    EnterpriseSupportModule,
    GEPA,
    dspy,
    judge_lm,
    metric_factuality,
    mlflow,
):

    # --- 5. RUN OPTIMIZATION ---
    print("\n--- STARTING ENTERPRISE OPTIMIZATION ---")

    # --- 4a. DEFINE ENTERPRISE DATASETS ---
    # We need specific examples that have 'tier' and 'user_query' for the metric.
    # We include 'final_answer' as the ground truth.

    enterprise_trainset = [
        # Gold + Refund -> Instant
        dspy.Example(user_id="user_123", message="I need a refund for this.", user_query="I need a refund for this.", tier="Gold", 
                     final_answer="Hello Alice, as a Gold member, I have processed an instant refund for you.").with_inputs('user_id', 'message'),
        # Bronze + Refund -> 5 Days
        dspy.Example(user_id="user_456", message="Refund please.", user_query="Refund please.", tier="Bronze", 
                     final_answer="Hello Bob, I have submitted your refund request. It will be processed in 5 business days.").with_inputs('user_id', 'message'),
        # Gold + General
        dspy.Example(user_id="user_123", message="Where is my order?", user_query="Where is my order?", tier="Gold", 
                     final_answer="Hello Alice, let me check the status of your priority order.").with_inputs('user_id', 'message'),
        # Bronze + General
        dspy.Example(user_id="user_999", message="Do you ship to Alaska?", user_query="Do you ship to Alaska?", tier="Bronze", 
                     final_answer="Hello Valued Customer, yes we ship to Alaska using standard ground shipping.").with_inputs('user_id', 'message'),
    ]

    enterprise_valset = [
        # --- Gold Members (Instant Refund / Priority) ---
        dspy.Example(user_id="user_123", message="This is broken, refund me.", user_query="This is broken, refund me.", tier="Gold", 
                     final_answer="Hello Alice, since you are a Gold member, I've issued an instant refund.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123_vip", message="Return this item.", user_query="Return this item.", tier="Gold", 
                     final_answer="Hello VIP, I can process that return immediately for you.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="I want my money back.", user_query="I want my money back.", tier="Gold", 
                     final_answer="Hello Alice, I have processed an instant refund to your card.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Billing error, refund needed.", user_query="Billing error, refund needed.", tier="Gold", 
                     final_answer="Hello Alice, I've corrected the error and issued an instant refund.").with_inputs('user_id', 'message'),

        dspy.Example(user_id="user_123", message="What is the eta?", user_query="What is the eta?", tier="Gold", 
                     final_answer="Hello Alice, your priority shipment is arriving tomorrow.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Connect me to support.", user_query="Connect me to support.", tier="Gold", 
                     final_answer="Hello Alice, connecting you to a dedicated Gold support agent now.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Discount code?", user_query="Discount code?", tier="Gold", 
                     final_answer="Hello Alice, here is your exclusive Gold member discount.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_123", message="Change my address.", user_query="Change my address.", tier="Gold", 
                     final_answer="Hello Alice, I've updated your profile immediately.").with_inputs('user_id', 'message'),

        # --- Bronze Members (Standard / Wait) ---
        dspy.Example(user_id="user_456", message="Refund this.", user_query="Refund this.", tier="Bronze", 
                     final_answer="Hello Bob, I've started the refund process. Expect it in 5-7 days.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="Item never arrived, refund.", user_query="Item never arrived, refund.", tier="Bronze", 
                     final_answer="Hello Valued Customer, I'll open a claim. Refunds take about 5 days.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Money back please.", user_query="Money back please.", tier="Bronze", 
                     final_answer="Hello Valued Customer, return processing takes up to 5 business days.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="Wrong size, refund.", user_query="Wrong size, refund.", tier="Bronze", 
                     final_answer="Hello Valued Customer, once we receive the item, we will refund you in 5 days.").with_inputs('user_id', 'message'),

        dspy.Example(user_id="user_456", message="Shipping time?", user_query="Shipping time?", tier="Bronze", 
                     final_answer="Hello Bob, standard shipping is 3-5 business days.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_999", message="Is this in stock?", user_query="Is this in stock?", tier="Bronze", 
                     final_answer="Hello Valued Customer, yes it is in stock.").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_888", message="Help me.", user_query="Help me.", tier="Bronze", 
                     final_answer="Hello Valued Customer, I am here to help. What do you need?").with_inputs('user_id', 'message'),
        dspy.Example(user_id="user_777", message="Cancel order.", user_query="Cancel order.", tier="Bronze", 
                     final_answer="Hello Valued Customer, I can cancel that for you if it hasn't shipped.").with_inputs('user_id', 'message'),
    ]

    mlflow.end_run() 

    # CRITICAL FIX: Disable autologging during optimization to prevent 'NonRecordingSpan' errors.
    # mlflow.dspy.autolog(disable=True)
    mlflow.dspy.autolog(
        log_traces=True,              # Log inference traces
        log_traces_from_compile=True, # Log traces during optimization (Crucial for GEPA)
        log_compiles=True,            # Log optimization progress
        log_evals=True                # Log evaluation results
    )

    with mlflow.start_run(run_name="Enterprise_RAG_Fixed"):
        rag_optimizer = GEPA(
            metric=metric_factuality, 
            max_metric_calls=100,  # Strict cap. We can also set it to auto="light" for quick experimentation
            num_threads=16,        # Important for notebook/Marimo stability
            track_stats=True,
            use_merge=False,
            reflection_lm=judge_lm
        )

        print("Start Optimization Loop... (This evolves the instruction)")

        # optimizer.compile() executes the optimization algorithm (GEPA).
        # - EnterpriseSupportModule(): The DSPy module/program to refine.
        # - enterprise_trainset: The golden set customized for Enterprise policy.
        # - enterprise_valset: The validation set.
        rag_optimized_agent = rag_optimizer.compile(EnterpriseSupportModule(), trainset=enterprise_trainset, valset=enterprise_valset)

        # EXTRACT THE WINNING PROMPT
        # We dig into the compiled object to find the instruction string that won.
        optimized_instruction = rag_optimized_agent.prog.predictors()[0].signature.instructions
        print("Final Instruction:-", optimized_instruction)

        mlflow.log_param("final_instruction", optimized_instruction)
        print("Optimization Complete.")
    return enterprise_valset, rag_optimized_agent


@app.cell
def _(mo):
    mo.md(r"""
    #### Evaluate the Enterprise Agent
    """)
    return


@app.cell
def _(
    EnterpriseSupportModule,
    Evaluate,
    enterprise_valset,
    metric_factuality,
    rag_optimized_agent,
):
    rag_optimized_evaluate = Evaluate(
        devset=enterprise_valset, 
        metric=metric_factuality, 
        num_threads=16, 
        display_progress=True, 
        display_table=5
    )

    score = rag_optimized_evaluate(rag_optimized_agent)
    print(f"Optimized Agent Performance: {score}%")

    base_score = rag_optimized_evaluate(EnterpriseSupportModule())
    print(f"Default Agent Performance: {base_score}%")
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Graphviz diagram showing Training set performance
    """)
    return


@app.cell
def _(dag_to_dot, find_dominator_programs, graphviz, rag_optimized_agent):
    rag_pareto_front_programs = find_dominator_programs(rag_optimized_agent.detailed_results.per_val_instance_best_candidates, rag_optimized_agent.detailed_results.val_aggregate_scores)

    rag_dot_source = dag_to_dot(
        rag_optimized_agent.detailed_results.parents,
        rag_pareto_front_programs,
        rag_optimized_agent.detailed_results.best_idx,
        rag_optimized_agent.detailed_results.val_aggregate_scores
    )

    graphviz.Source(rag_dot_source)
    return


@app.cell
def _(message, original_enterprise_response, rag_optimized_agent, user_id):
    # --- 6. VERIFICATION: GENERATE A TRACE ---
    # Now that optimization is done, we re-enable tracing to see the final result.

    # Run the Optimized Agent on a test input
    # This SINGLE call will be traced beautifully in MLflow.
    print("Running optimized agent on test query...")
    test_response = rag_optimized_agent(user_id=user_id, message=message)

    print(f"Final Optimized Agent Response: {test_response.final_answer}")
    print("--------------------------------------------------\n")
    print(f"original enterprise response: {original_enterprise_response.final_answer}")
    print("--------------------------------------------------\n")
    return


if __name__ == "__main__":
    app.run()

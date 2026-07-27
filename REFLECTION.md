REFLECTION -- Assignment 5 (R)

1. How does the AI model performance compare?
Both manual and AI versions show similar accuracy (LDA ~0.97-0.98 on the Iris dataset). The caret package produces consistent results regardless of how the code is written. The main differences were in code style, not in model performance.

2. How does the AI project structure compare?
The AI version is more compact, combining steps that the manual version keeps separate. The manual version follows the tutorial's pedagogical structure with explicit steps. Both approaches produce equivalent results.

3. Would you trust the AI version without doing Part A?
No. Understanding how cross-validation works, what the confusion matrix means, and how to interpret the model comparison plot are skills that only come from doing it manually. An AI can produce the code, but it cannot teach the intuition.

4. What would you miss without Part A?
The hands-on experience with caret's formula syntax and train() function. The manual version forced me to understand how the different algorithms are specified and tuned.

Note: R packages (caret, e1071, etc.) need to be installed before running. Use 'conda env create -f environment.yml' to set up the environment, or install via R: install.packages(c('caret','e1071','randomForest'))

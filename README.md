# Rule-Based AI Chatbot

## Description
[span_0](start_span)[span_1](start_span)This project is a foundational rule-based Artificial Intelligence chatbot, developed as Project 1 for the DecodeLabs Industrial Training Kit (Batch 2026)[span_0](end_span)[span_1](end_span). [span_2](start_span)It is designed to simulate basic human interaction through pure programmatic decision-making[span_2](end_span). 

Key features of this chatbot architecture include:
* **[span_3](start_span)Continuous Input Loop:** The chatbot operates in a continuous 'while' cycle[span_3](end_span). [span_4](start_span)The loop remains active until a specific exit command is triggered[span_4](end_span).
* **[span_5](start_span)Input Sanitization:** The system normalizes raw user input data[span_5](end_span). [span_6](start_span)It is built to automatically handle case and whitespace formatting[span_6](end_span).
* **[span_7](start_span)Optimized Knowledge Base:** The chatbot avoids performance issues associated with a standard if-elif ladder[span_7](end_span). [span_8](start_span)Instead, it utilizes a dictionary containing 5+ predefined intents[span_8](end_span). [span_9](start_span)This provides instant $O(1)$ lookup efficiency regardless of the number of rules[span_9](end_span).
* **[span_10](start_span)Fallback Mechanism:** A default response strategy is included to handle unknown inputs[span_10](end_span). [span_11](start_span)This lookup and fallback process functions as a single atomic operation[span_11](end_span).

## How to Run
[span_12](start_span)[span_13](start_span)The project utilizes standard Python constructs such as the `while True` loop and `.get()` dictionary methods[span_12](end_span)[span_13](end_span). To start the chatbot, use the following commands:

1. Open your terminal or command prompt.
2. Navigate to your project directory.
3. Run the script using the following command:
   ```bash
   python project#1.py

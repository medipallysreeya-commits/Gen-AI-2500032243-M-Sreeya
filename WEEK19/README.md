# Week 19: Prompt Registry and Version Management Using Python

## Project Overview

This project demonstrates how to create a simple Prompt Registry using Python. It allows users to store, manage, and retrieve different versions of system prompts and user prompts.

The main objective is to organize prompts efficiently and make it easy to switch between different prompt versions without modifying the main program.

## Objectives

- Understand prompt management and version control.
- Create separate directories for system and user prompts.
- Store multiple versions of prompts in text files.
- Load prompts dynamically using Python.
- Accept user input to select prompt versions.
- Generate customized prompts using string formatting.

## Technologies Used

- **Programming Language:** Python
- **Library:** pathlib
- **Concepts:** File Handling, Functions, String Formatting, User Input, Directory Management.

## Project Structure

```text
prompt_registry/
│
├── system/
│   ├── v1.txt
│   └── v2.txt
│
└── user/
    ├── v1.txt
    └── v2.txt
```

##  Working Process

1. Import the `Path` class from the pathlib library.
2. Create a main directory named `prompt_registry`.
3. Create separate folders for system and user prompts.
4. Define two versions of system prompts.
5. Define two versions of user prompts.
6. Store all prompt versions in individual text files.
7. Create a `load_prompt()` function to retrieve the selected prompt.
8. Accept the topic and prompt versions from the user.
9. Load the selected prompts and format the user prompt.
10. Display the final system prompt, user prompt, and selected versions.

## Sample Input

```text
Enter topic: Python Functions
Enter system version (v1/v2): v2
Enter user version (v1/v2): v2
```

## Sample Output

```text
SYSTEM PROMPT:

You are an expert Python programming teacher.
Provide a definition, real-world example,
Python code, output and interview questions.


USER PROMPT:

Explain Python Functions for a beginner
with a practical example.


Selected system version: v2
Selected user version: v2
```

## Key Concepts Learned

- **Pathlib:** Used to create and manage file paths.
- **Directory Management:** Created directories using `mkdir()`.
- **File Handling:** Stored and retrieved prompts using `write_text()` and `read_text()`.
- **Functions:** Created a reusable prompt loader.
- **String Formatting:** Used `.format()` to replace placeholders dynamically.
- **Prompt Versioning:** Managed multiple prompt versions independently.

##  Conclusion

Through this project, I learned how to build a basic Prompt Registry using Python. It helped me understand how system prompts and user prompts can be stored, organized, and loaded dynamically.

This approach provides a simple foundation for managing prompts in Generative AI applications and can be extended to support more versions and advanced prompt management techniques.

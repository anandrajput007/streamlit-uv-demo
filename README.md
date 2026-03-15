# Streamlit UV Demo App

This is a simple demo application built using **Python**, **uv**, and **Streamlit**.

The application provides a small web interface where users can enter text and see the **reversed output** instantly.
The purpose of this project is to demonstrate how to build a lightweight Python web application using **uv for dependency management** and **Streamlit for interactive UI development**.

---

## Features

* Simple interactive web UI built with Streamlit
* Enter any text and instantly see the reversed result
* Lightweight and beginner-friendly example
* Uses **uv** for fast dependency management
* Includes **Windows run script (`run.bat`)** for easy startup

---

## Technologies Used

* Python
* uv (Python package and environment manager)
* Streamlit (Python web UI framework)

---

## Project Structure

```
streamlit-uv-demo
│
├── main.py          # Streamlit application
├── pyproject.toml   # Project dependencies
├── uv.lock          # Locked dependency versions
├── run.bat          # Windows run script
├── README.md
└── .gitignore
```

---

## How It Works

1. The user enters text in the input field.
2. The application processes the input using a Python function.
3. The function reverses the text.
4. The reversed text is displayed on the screen.

Example:

Input

```
hello world
```

Output

```
dlrow olleh
```

---

## Running the Application

### Option 1 — Using the Run Script (Recommended)

On **Windows**, simply run:

```
run.bat
```

The script will automatically:

* Check if **uv** is installed
* Install **uv** if missing
* Install project dependencies
* Start the Streamlit application

---

### Option 2 — Run Manually

Install dependencies:

```
uv sync
```

Run the application:

```
uv run streamlit run main.py
```

---

## Access the Application

After starting the application, open your browser and go to:

```
http://localhost:8501
```

You will see the Streamlit interface where you can test the text reversal feature.

---

## Example Code

```python
import streamlit as st

st.title("UV + Streamlit Demo")

st.write("Enter text below and see it reversed.")

user_input = st.text_input("Enter text")

if st.button("Process"):
    reversed_text = user_input[::-1]
    st.success(f"Result: {reversed_text}")
```

---

## Purpose of This Project

This project is intended for learning how to:

* Manage Python projects using **uv**
* Build quick UI applications using **Streamlit**
* Create small interactive Python tools
* Share runnable Python applications using simple startup scripts

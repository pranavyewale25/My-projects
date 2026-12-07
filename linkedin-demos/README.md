# LinkedIn Portfolio Demos

AI-assisted recreations and new practice demos prepared for Pranav Rakesh Yewale. The recreations are fresh implementations based on the project titles. Use only synthetic data or your own material when trying them.

| LinkedIn project or skill | Demo | Run from this folder |
| --- | --- | --- |
| AI Resume Analyzer · Python, text processing | Compares your own UTF-8 resume with target skill keywords | `python resume_analyzer.py sample_resume.txt Python SQL Docker` |
| AI Chatbot · Python, OpenAI API | Terminal chat with offline mode and optional multi-turn OpenAI integration | `python chatbot.py` |
| Hotel Booking System · Java | Book, list, and cancel sample room reservations | `java BookingDemo.java hotel` |
| Railway Reservation System · Java | Book, list, and cancel sample seat reservations | `java BookingDemo.java railway` |
| Calculator with GUI · Python | Four-operation calculator using Tkinter | `python calculator.py` |
| Artificial Intelligence, Machine Learning | Naive Bayes support ticket classifier trained on synthetic examples | `python ticket_classifier.py "reset my password"` |
| C++, Computer Graphics, Data Visualization, HTML | C++ generates an SVG bar chart and an HTML page displays it with a data table | Compile and generate the chart as shown below |

## Booking demo

Use Java 17 or later. In either mode try `book 2030-01-15 2 Alex`, then book the same date and unit again to check duplicate handling. Use `list 2030-01-15` and `cancel 2030-01-15 2` to finish. The demonstration stores bookings in memory for the current session.

## Live chatbot

Install the OpenAI Python SDK with `python -m pip install openai` and set `OPENAI_API_KEY` in your environment. Run `python chatbot.py --model YOUR_MODEL_ID` using a model your account supports. Live mode sends prompts to OpenAI and can incur API charges. Offline mode echoes input and requires no dependencies or API key.

## C++ visualization

With a C++17 compiler, run `g++ -std=c++17 usage_chart.cpp -o usage_chart`. Run `./usage_chart > usage.svg` from Bash or PowerShell 7.4 or later, then open `index.html`. The chart and accompanying table use the same five sample values.

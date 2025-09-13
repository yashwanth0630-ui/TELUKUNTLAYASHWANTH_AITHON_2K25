# Campus Chatbot

This project is a web-based AI chatbot designed to assist users with queries related to campus schedules, facilities, dining options, library services, and administrative procedures. It is built using the Flask web framework and follows a modular structure for easy extension and maintenance.

## Project Structure

```
campus-chatbot
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── chatbot
│   │   ├── __init__.py
│   │   └── logic.py
│   ├── database
│   │   ├── __init__.py
│   │   └── campus_db.py
│   ├── routes
│   │   ├── __init__.py
│   │   └── endpoints.py
│   └── utils
│       ├── __init__.py
│       └── helpers.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd campus-chatbot
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python app/main.py
   ```

2. Send a POST request to the `/chat` endpoint with a JSON body containing the user's query:
   ```json
   {
       "query": "What are the library hours?"
   }
   ```

3. The chatbot will respond with the relevant information based on the query.

## Features

- **Schedules**: Get information about class schedules for different days.
- **Facilities**: Inquire about campus facilities and their operating hours.
- **Dining**: Find out dining options and menus available on campus.
- **Library Services**: Access information regarding library services and procedures.
- **Administrative Procedures**: Get details about administrative processes like admissions and fees.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.
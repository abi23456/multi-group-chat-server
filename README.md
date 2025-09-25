# Multi-Group Chat Server

This project implements a multi-group chat server using Python's socket programming. It allows multiple clients to connect, join different chat groups, and communicate with each other in real-time.

## Features

- Multi-client support
- Group management
- Message broadcasting within groups
- Chat history management
- Message expiry handling

## Project Structure

```
multi-group-chat-server
├── src
│   ├── server.py        # Main server logic
│   ├── client.py        # Client-side logic
│   ├── groups           # Group management logic
│   │   └── __init__.py
│   └── utils            # Utility functions
│       └── __init__.py
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd multi-group-chat-server
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Starting the Server

Run the server using the following command:
```
python src/server.py
```

### Running the Client

In a separate terminal, run the client:
```
python src/client.py
```

Follow the prompts to join a group and start chatting.

## Contributing

Feel free to submit issues or pull requests for improvements and bug fixes. 

## License

This project is licensed under the MIT License.
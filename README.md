# Async API Client - Gen AI

## Overview

This project is an asynchronous API client built using Python's "asyncio" and "aiohttp" libraries. It was developed as a learning project to gain hands-on experience with concepts commonly used in production-grade backend systems such as asynchronous programming, retry mechanisms, concurrency control, structured logging, and custom exception handling.

The application fetches Pokémon data concurrently from the PokeAPI while ensuring that failures are handled gracefully through retries and custom exceptions.

Although the project uses the PokeAPI as a data source, the architecture is designed in a way that can be extended to work with other APIs in real-world applications.

---

## Features

* ⚡ Fetch data from multiple APIs concurrently using asynchronous programming.
* 🔄 Automatic retry mechanism with exponential backoff and jitter.
* 🚦 Concurrency control using semaphores to avoid overwhelming external services.
* 📝 Structured logging to both console and log files.
* ⚙️ Centralized configuration management using dataclasses.
* 🚨 Custom exception hierarchy for cleaner error handling.
* 🔒 Proper resource management through asynchronous context managers.

---

## Project Structure

```
async-api-client-gen-ai/
│
├── client.py               # Core async API client implementation
├── configuration.py        # Application configuration settings
├── exception_Handler.py    # Custom exception classes
├── logger_system.py        # Logging configuration
├── app.log                 # Generated log file
├── README.md
└── requirements.txt
```

---

## Technologies Used

| Technology  | Purpose                     |
| ----------- | --------------------------- |
| Python 3    | Core programming language   |
| asyncio     | Asynchronous task execution |
| aiohttp     | Asynchronous HTTP client    |
| logging     | Application logging         |
| dataclasses | Configuration management    |

---

## How It Works

The application performs the following steps:

1. Creates an asynchronous HTTP session.
2. Reads configuration settings such as timeout duration, retry attempts, and concurrency limits.
3. Fetches Pokémon data concurrently using asynchronous tasks.
4. Limits the number of simultaneous requests using semaphores.
5. Retries failed requests using exponential backoff.
6. Logs successful operations and failures.
7. Closes the HTTP session automatically once execution is complete.

---

## Retry Strategy

The project implements a retry mechanism for transient failures such as network timeouts.

### Exponential Backoff

The delay between retries increases exponentially according to the formula:

```
delay = base_delay × (2^attempt) + jitter
```

Example:

| Attempt | Approximate Delay |
| ------- | ----------------- |
| 1       | 1 second          |
| 2       | 2 seconds         |
| 3       | 4 seconds         |

A small random jitter is added to prevent multiple clients from retrying simultaneously.

---

## Concurrency Control

To prevent excessive simultaneous requests, the project uses an `asyncio.Semaphore`.

```python
self.semaphore = asyncio.Semaphore(self.config.ConcurrencyLimit)
```

Only a fixed number of requests can execute concurrently, helping maintain responsible API usage.

---

## Logging System

The application logs events to:

* The console for real-time monitoring.
* A file named `app.log` for persistent record keeping.

Example log format:

```
2026-06-15 14:30:45 - Client - INFO - Pokemon Name: bulbasaur
```

The logging system captures:

* Application startup and shutdown.
* Successfully fetched Pokémon names.
* Retry attempts.
* Invalid URLs.
* Server response errors.
* Exhausted retry attempts.

---

## Exception Handling

The project defines a custom exception hierarchy to improve readability and maintainability.

### Custom Exceptions

```python
AsyncAPIError
├── MaximumRetryAttemptsReached
├── InvalidUrl
├── TimeoutError
└── ResponseError
```

This approach enables the application to distinguish between different failure scenarios and respond appropriately.

---

## Configuration Management

Application settings are centralized using a frozen dataclass.

Example configurations include:

```python
RetryAttempts = 3
ConcurrencyLimit = 10
RateLimit = 10
Timeout = 10
```

The list of API endpoints is also managed within the configuration module.

---

## Sample Output

```
Pokemon Name: bulbasaur
Pokemon Name: ivysaur
Pokemon Name: venusaur
...
```

If an error occurs:

```
ERROR - All retry attempts exhausted for <url>
```

---

## What I Learned

Through this project, I gained practical experience in:

* Writing asynchronous Python applications.
* Managing concurrent API requests efficiently.
* Designing retry mechanisms using exponential backoff.
* Implementing structured logging systems.
* Creating custom exceptions for cleaner error handling.
* Organizing Python projects into modular components.

This project represents an important step in my journey toward becoming a data professional with strong software engineering fundamentals.

---

## Future Improvements

Potential enhancements include:

* Adding comprehensive unit tests.
* Implementing token bucket rate limiting.
* Supporting multiple response formats.
* Externalizing configuration through environment variables.
* Containerizing the application using Docker.
* Integrating CI/CD workflows using GitHub Actions.

---

## Author

**Abishek**

Aspiring AI Engineer with a strong interest in Python, AI solution architecture, and software engineering practices.

---

## Acknowledgements

* Python Documentation
* aiohttp Documentation
* asyncio Documentation
* PokeAPI for providing the public API used in this project

<<<<<<< HEAD

# ShopScale
### Distributed Product Search & Intelligent Inventory Management System

## Overview

ShopScale is a Python-based simulation of a distributed
e-commerce backend.

It demonstrates how product data can be distributed
across multiple server nodes while supporting efficient
search, caching, inventory management and fault tolerance.

## Features

- Distributed product storage across three server nodes
- Product replication
- Dictionary-based inverted indexing
- LRU caching
- Product search and filtering
- Server failure and recovery simulation
- Thread-safe inventory management
- Concurrent customer simulation
- Basic demand prediction
- Cached vs uncached performance benchmarking
- Automated unit testing

## Technologies

- Python 3
- Object-Oriented Programming
- Data Structures and Algorithms
- Threading and Synchronization
- Python Standard Library
- Git and GitHub

## Architecture

Three simulated server nodes store product information.
Each product has a primary node and a replica.

The search system checks cached results first.
If no cached result exists, it searches active nodes
using the product index.

Inventory operations use locks to prevent unsafe
concurrent updates.

## How to Run

Clone the repository.

Run:

python -m venv .venv

Activate the virtual environment on Windows:

.venv\Scripts\activate

Start the application:

python -m shopscale.main

## Run Tests

python -m unittest discover -s tests -v

## Key Concepts Demonstrated

- Distributed Systems
- Data Replication
- Fault Tolerance
- Indexing
- Caching
- Multithreading
- Race Conditions
- Synchronization
- Time Complexity
- Performance Optimization

## Limitations

This is an educational distributed-system simulation.
It does not use actual network-connected servers or
production-grade distributed databases.

## Future Enhancements

- Persistent database storage
- Actual network-based communication
- AWS cloud deployment
- Improved demand forecasting
- Authentication and authorization
- Monitoring and logging
=======
# ShopScale
Python-based distributed product search and intelligent inventory management system demonstrating caching, indexing, replication, fault tolerance and concurrency.
>>>>>>> ab35f2d31cc9fd523fcfd8416d383466ea09eb79

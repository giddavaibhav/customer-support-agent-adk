# AI Customer Support Agent

## Overview

AI Customer Support Agent built using Python and Google's Gemini API. The agent classifies user queries and answers shipping-related questions while politely declining unrelated requests.

## Features

* Shipping FAQ Support
* Query Classification
* Delivery Information
* Order Tracking Guidance
* Returns & Refund Support
* Gemini AI Integration

## Tech Stack

* Python
* Google Gemini API
* Google Generative AI SDK

## Project Structure

customer-support-agent/

├── app/

│ └── agent.py

├── requirements.txt

├── README.md

└── .gitignore

## How It Works

1. User enters a query.
2. Agent classifies whether it is shipping-related.
3. If shipping-related, Gemini generates an answer using the FAQ.
4. If unrelated, the agent politely declines.

## Sample Questions

* How much is standard shipping?
* Where can I track my order?
* How long does delivery take?
* What is your return policy?

## Future Improvements

* Web Interface
* Database Integration
* Real-Time Order Tracking
* Multi-Agent Workflow using Google ADK

## Author

Vaibhav Gidda

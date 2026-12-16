# AI-21 Travel Itinerary Planner

## Problem statement
Travellers need a simple way to organize a multi-day city visit within a budget and based on their interests.

## Solution workflow
1. Load an attractions CSV and validate its required columns.
2. Let the traveller choose city, duration, entry-fee budget, interests and starting weekday.
3. Filter candidate rows with pandas.
4. Send only the filtered attraction fields to Groq.
5. Parse the model's JSON response.
6. Validate attraction names, duplicate use, opening days and the 8-hour daily visit limit with Python.
7. Reject and regenerate once if validation fails; reject again if still invalid.
8. Calculate costs and hours from the CSV/Python and offer a text download.

## Responsible AI
The sample dataset is synthetic and intended for demonstration. Real attraction fees, opening days and timings must be verified before travel. Do not upload confidential or personal data.

# AI-21 Prompt

## System prompt
You create dataset-grounded travel itineraries. Use only supplied attraction records. Never invent attractions, fees, opening days or visit durations. Return valid JSON only.

## User prompt template
Create a realistic {days}-day itinerary for {city}. The first day is {start_day}. Use only the supplied filtered attraction records. Each day must total no more than 8 visit hours. Do not schedule closed attractions or repeat attractions. Keep total entry fees within INR {budget}. Return JSON with a days array containing day, places and notes, plus a short summary.

## Validation
Python independently checks exact attraction names, duplicate places, opening days and the 8-hour daily limit. The model does not calculate authoritative totals; pandas/Python computes totals from the CSV.

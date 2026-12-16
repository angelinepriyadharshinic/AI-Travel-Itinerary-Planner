# AI-21 Travel Itinerary Planner – Test Log

## Testing Summary

- Project: AI Travel Itinerary Planner
- Dataset: attractions.csv
- Dataset size: 80 attractions
- AI Model: openai/gpt-oss-120b (Groq API)

## Test Cases

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Chennai, 2 days, ₹500 | Valid itinerary | Passed |
| 2 | Bengaluru, 1 day, ₹500 | Valid itinerary | Pending verification |
| 3 | Mumbai, 2 days, ₹500 | Valid itinerary | Pending verification |
| 4 | Delhi, 2 days, ₹500 | Valid itinerary | Pending verification |
| 5 | Hyderabad, 1 day, ₹300 | Valid itinerary | Pending verification |
| 6 | Kochi, 2 days, ₹500 | Valid itinerary | Pending verification |
| 7 | Jaipur, 1 day, ₹500 | Valid itinerary | Pending verification |
| 8 | Pune, 2 days, ₹500 | Valid itinerary | Pending verification |
| 9 | Chennai, 1 day, ₹500 | Valid itinerary | Pending verification |
| 10 | Chennai, 1 day, ₹0 | No matching attractions | Pending verification |

## Edge Case Testing

1. One-day trip with multiple interests: Verify the daily visit time does not exceed 8 hours.
2. City with no matching attractions: Display a clear no-results message.

## Prompt Improvement

Initial prompt: Generate a travel itinerary using the available attractions.

Improved prompt: Generate a day-wise itinerary using only the supplied dataset. Follow opening days, avoid duplicate attractions, maintain an 8-hour daily visit limit and stay within the total budget. Return structured JSON.

## Improvement and Re-test

Python validation was added to check attraction names, opening days, duplicate places and daily visit hours. Invalid AI output is rejected and regeneration is attempted once.

Re-test outcome: Record the actual result after testing.

## Responsible AI

- Only dataset attractions are permitted.
- Python calculates entry costs and visit hours.
- Real travel timings and fees must be verified.
- API keys must remain private.
- No confidential personal data is uploaded.
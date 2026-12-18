# AI Travel Itinerary Planner (AI-21)

## Student Information

- **Name:** Angeline Priyadharshini C.
- **Course:** Generative AI Portfolio
- **Project:** AI-21 – Travel Itinerary Planner
- **Technologies:** Python, Streamlit, Pandas, Groq API, Git and GitHub

## Project Overview

The AI Travel Itinerary Planner is a Generative AI-powered web application that creates personalized, day-wise travel itineraries based on destination, travel duration, interests and entry-fee budget.

It uses a structured attractions dataset and Groq API to generate travel plans while applying Python-based validation.

## Problem Statement

Planning a trip requires selecting suitable attractions, managing entry fees, checking opening days and organizing visits within a limited duration.

This application simplifies the process by generating structured travel itineraries based on user preferences.

## Objectives

- Generate personalized day-wise travel itineraries.
- Recommend attractions from the available dataset.
- Respect the user's entry-fee budget.
- Consider attraction opening days.
- Maintain a maximum of 8 visit hours per day.
- Allow users to download generated itineraries.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and validation |
| Streamlit | Web application interface |
| Pandas | Dataset processing |
| Groq API | Generative AI integration |
| CSV | Attraction dataset |
| Git and GitHub | Version control and portfolio |
| Streamlit Community Cloud | Application deployment |

## Dataset

The file `data/attractions.csv` contains 80 synthetic sample attraction records across 8 Indian cities.

It includes information such as:
- City
- Attraction name
- Attraction type
- Entry fee
- Visit hours
- Opening days

**Note:** The dataset is intended for software demonstration and is not authoritative travel information.

## AI Model

- **Provider:** Groq
- **Model:** openai/gpt-oss-120b

## AI Workflow

1. User selects destination, number of days, budget and interests.
2. Pandas loads and filters the attractions dataset.
3. Relevant attraction information is provided to the AI model.
4. Groq generates a structured itinerary.
5. Python validates the generated plan.
6. The application displays the itinerary.
7. Users can download the itinerary as a text file.

## Validation

The application applies validation to:
- Attraction names against the dataset.
- Opening-day availability.
- Duplicate attractions.
- Daily visit-hour limits.
- Total entry-fee budget.

## Skills Learned

Through this project, I developed practical skills in:

1. Python programming and application development.
2. Prompt engineering and Generative AI.
3. Integrating external AI APIs using Groq.
4. CSV dataset processing using Pandas.
5. Building interactive web applications using Streamlit.
6. Validating AI-generated structured responses.
7. Error handling and debugging.
8. Git, GitHub and cloud deployment.
9. Responsible AI usage and API key security.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/angelinepriyadharshinic/AI-Travel-Itinerary-Planner.git
cd AI-Travel-Itinerary-Planner
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## Live Application

[AI Travel Itinerary Planner – Open Application](https://ai-travel-itinerary-planner-ftqmugcgt8jitg9stdsw2i.streamlit.app/)

## GitHub Repository

[View Source Code on GitHub](https://github.com/angelinepriyadharshinic/AI-Travel-Itinerary-Planner)

## Future Enhancements

- Integrate verified real-world attraction information.
- Include travel distance and transportation estimates.
- Add maps and location-based recommendations.
- Improve itinerary customization.
- Add more comprehensive automated testing.

## Conclusion

The AI Travel Itinerary Planner demonstrates how Generative AI can be integrated into a practical application. This project helped me understand API integration, prompt engineering, dataset processing, application development and validation of AI-generated outputs.
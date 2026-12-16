import os, json, re
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()
import pandas as pd
import streamlit as st
from groq import Groq

REQUIRED = ["place_id","city","attraction","type","entry_fee","visit_hours","open_days"]
WEEKDAYS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

st.set_page_config(page_title="AI Travel Itinerary Planner", page_icon="🧭", layout="wide")
st.title("🧭 AI Travel Itinerary Planner")
st.caption("Build a day-wise trip using only attractions in your uploaded CSV.")

uploaded = st.file_uploader("Upload attractions.csv", type=["csv"])
if uploaded:
    try:
        df = pd.read_csv(uploaded)
    except Exception as e:
        st.error(f"Could not read CSV: {e}")
        st.stop()
else:
    st.info("Using the included sample dataset. You can upload your own CSV above.")
    df = pd.read_csv("data/attractions.csv")

missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    st.error("CSV is missing required columns: " + ", ".join(missing))
    st.stop()
if df.empty:
    st.error("The uploaded CSV is empty.")
    st.stop()

for col in ["entry_fee","visit_hours"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
if df[["entry_fee","visit_hours"]].isna().any().any() or (df["visit_hours"] <= 0).any():
    st.error("entry_fee and visit_hours must contain valid numbers; visit_hours must be positive.")
    st.stop()

with st.expander("Preview dataset"):
    st.dataframe(df.head(20), use_container_width=True)
st.caption(f"Dataset loaded: {len(df)} attractions across {df['city'].nunique()} cities.")

cities = sorted(df["city"].dropna().astype(str).unique())
with st.form("trip_form"):
    c1,c2,c3 = st.columns(3)
    city = c1.selectbox("Destination city", cities)
    days = c2.number_input("Number of days", min_value=1, max_value=14, value=2)
    budget = c3.number_input("Total entry-fee budget (INR)", min_value=0, value=1000, step=100)
    interests = st.multiselect("Interests", sorted(df["type"].dropna().astype(str).unique()),
                               default=[])
    start_day = st.selectbox("First day of trip", WEEKDAYS, index=0)
    submitted = st.form_submit_button("Generate itinerary", type="primary")

def is_open(open_days, weekday):
    # Accepts strings such as Mon-Sun, Tue-Sun, Fri-Wed, Sun-Thu.
    text = str(open_days).replace(" ","")
    if text.lower() in ("daily","all"):
        return True
    if "-" not in text:
        return weekday in text.split(",")
    a,b = text.split("-",1)
    if a not in WEEKDAYS or b not in WEEKDAYS:
        return False
    i,j,k = WEEKDAYS.index(a), WEEKDAYS.index(b), WEEKDAYS.index(weekday)
    if i <= j:
        return i <= k <= j
    return k >= i or k <= j

def validate_plan(plan, candidates, trip_days, first_day):
    allowed = set(candidates["attraction"].astype(str))
    lookup = candidates.set_index("attraction").to_dict("index")
    if not isinstance(plan, dict) or not isinstance(plan.get("days"), list):
        return False, "Output must contain a days list."
    if len(plan["days"]) != trip_days:
        return False, f"Expected exactly {trip_days} days."
    seen=set()
    for idx, day in enumerate(plan["days"]):
        places=day.get("places", [])
        if not isinstance(places,list):
            return False, "Each day's places must be a list."
        total_hours=0
        weekday=WEEKDAYS[(WEEKDAYS.index(first_day)+idx)%7]
        for place in places:
            name = place if isinstance(place,str) else place.get("attraction")
            if name not in allowed:
                return False, f"Unknown attraction: {name}"
            if name in seen:
                return False, f"Duplicate attraction: {name}"
            seen.add(name)
            row=lookup[name]
            total_hours += float(row["visit_hours"])
            if not is_open(row["open_days"], weekday):
                return False, f"{name} is closed on {weekday}."
        if total_hours > 8:
            return False, f"Day {idx+1} exceeds 8 visit hours ({total_hours:.1f})."
    return True, "Plan passed dataset, opening-day and 8-hour validation."

if submitted:
    candidates=df[df["city"].astype(str)==city].copy()
    if interests:
        candidates=candidates[candidates["type"].astype(str).isin(interests)]
    candidates=candidates[candidates["entry_fee"] <= budget]
    if candidates.empty:
        st.warning("No attractions match this city, interests and per-attraction budget. Try changing your filters.")
        st.stop()

    # Send only required fields and filtered rows to the model.
    prompt_data=candidates[["attraction","type","entry_fee","visit_hours","open_days"]].to_dict("records")
    prompt=f"""Create a realistic {int(days)}-day itinerary for {city}.
Use ONLY the attractions in this JSON dataset. Do not invent places, fees or hours.
The first day is {start_day}. Each day must have at most 8 total visit_hours.
Only schedule a place when its open_days includes that weekday.
Do not repeat attractions. Keep total entry fees across the whole trip within INR {int(budget)}.
Return ONLY valid JSON in this exact shape:
{{"days":[{{"day":1,"places":["exact attraction name"],"notes":"practical order and rest break"}}],"summary":"short shareable summary"}}
Dataset: {json.dumps(prompt_data, ensure_ascii=False)}"""

    try:
        api_key = st.secrets.get("GROQ_API_KEY", None)
    except Exception:
        api_key = None
    api_key = api_key or os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("Groq API key not found. Add GROQ_API_KEY to Streamlit Secrets or your local .env file.")
        st.stop()
    try:
        client=Groq(api_key=api_key)
        response=client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role":"system","content":"You create dataset-grounded travel plans and return strict JSON only."},
                      {"role":"user","content":prompt}],
            temperature=0.2,
            response_format={"type":"json_object"}
        )
        plan=json.loads(response.choices[0].message.content)
        valid,message=validate_plan(plan,candidates,int(days),start_day)
        if not valid:
            st.warning(f"First AI plan rejected: {message}. Regenerating once.")
            retry_prompt=prompt+"\nYour previous output failed validation: "+message+". Regenerate a valid plan."
            response=client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role":"system","content":"Return strict JSON only. Follow every constraint."},
                          {"role":"user","content":retry_prompt}],
                temperature=0.1,
                response_format={"type":"json_object"}
            )
            plan=json.loads(response.choices[0].message.content)
            valid,message=validate_plan(plan,candidates,int(days),start_day)
        if not valid:
            st.error("The regenerated plan still failed validation and was rejected: "+message)
            st.stop()

        lookup=candidates.set_index("attraction").to_dict("index")
        trip_cost=sum(float(lookup[(p if isinstance(p,str) else p["attraction"])]["entry_fee"])
                       for d in plan["days"] for p in d.get("places", []))
        if trip_cost > float(budget):
            st.error(f"Plan rejected: total entry cost ₹{trip_cost:.0f} exceeds your ₹{int(budget)} budget.")
            st.stop()
        lines=[f"TRAVEL ITINERARY: {city}",f"Duration: {int(days)} days",""]
        for idx, day in enumerate(plan["days"]):
            names=[p if isinstance(p,str) else p["attraction"] for p in day["places"]]
            cost=sum(float(lookup[n]["entry_fee"]) for n in names)
            hours=sum(float(lookup[n]["visit_hours"]) for n in names)
            st.subheader(f"Day {idx+1}")
            st.write(" • ".join(names) if names else "Relax / free time")
            st.write(day.get("notes",""))
            st.caption(f"Entry cost: ₹{cost:.0f} · Visit time: {hours:.1f} hours")
            lines += [f"Day {idx+1}: {', '.join(names)}",day.get("notes",""),
                      f"Entry cost: INR {cost:.0f}; visit time: {hours:.1f} hours",""]
        st.subheader("Trip summary")
        st.write(plan.get("summary",""))
        lines += ["Trip summary:",plan.get("summary",""),
                  "Note: Verify opening days, fees and timings before travel."]
        st.success(message)
        st.download_button("Download itinerary (.txt)","\n".join(lines),
                           file_name=f"{city.lower()}_itinerary.txt",mime="text/plain")
        st.caption("Responsible AI: timings and fees are dataset estimates; verify them before travel.")
    except Exception as e:
        st.error(f"Could not generate itinerary. Check your API key, network and Groq availability. Details: {e}")

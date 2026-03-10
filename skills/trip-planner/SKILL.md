---
name: trip-planner
description: Plan trips, find accommodations, search flights, and research destinations for Alex. Use when asked to find an Airbnb, hotel, flight, restaurant, or plan any travel itinerary. Integrates with browser to check live availability on Airbnb, Google Flights, Booking.com, etc. Alex's context: based in France (GMT+1), often travels from Marseille/Marignane (MRS). Prefer cosy, well-rated stays in central neighborhoods. Budget: mid-range unless specified.
---

# Trip Planner

## Alex's Travel Profile
- **Home base:** Marseille / Marignane (MRS)
- **Travel style:** cosy, central, well-rated. Not a party hostel guy.
- **Budget:** mid-range (~€80-200/night for accommodation) unless specified
- **Companion:** often travels with nsaussier@gmail.com (check calendar for context)

## Workflow

### Finding Accommodation
1. Check Alex's calendar first for exact dates and any existing bookings
2. Use browser to search Airbnb: `https://www.airbnb.com/s/<city>/homes?checkin=YYYY-MM-DD&checkout=YYYY-MM-DD&adults=<n>`
3. Filter by: superhost, good reviews (4.8+), central neighborhood
4. Return top 3-5 options with: name, price/night, neighborhood, highlights, direct link

### Finding Flights
1. Use Google Flights: `https://www.google.com/travel/flights`
2. Default departure: Marseille (MRS) or nearest airport
3. Return: cheapest + best value options with airline, times, price, link

### Restaurants & Activities
- Use Perplexity search for curated local recommendations
- Cross-reference with Google Maps for ratings

## Browser Usage
- Use `openclaw browser` commands to navigate and extract live data
- Always grab direct booking links, not just category pages
- Screenshot if needed for visual confirmation

## Output Format
Present options as a clean list:
- Name + neighborhood
- Price
- 2-3 highlights
- Direct link

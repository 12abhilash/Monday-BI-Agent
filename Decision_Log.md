# Decision Log

## Assumptions
- The Monday.com boards contain valid deal and work order data.
- Revenue values are stored in one of the value/amount/revenue columns.

## Design Decisions
- Connected directly to Monday.com GraphQL API.
- Used Streamlit for the dashboard.
- Used Pandas for data processing.
- Added leadership summary and revenue summary.
- Added keyword-based business question answering.

## Trade-offs
- Implemented keyword matching instead of a full AI language model.
- Focused on simplicity and reliability.

## Future Improvements
- Integrate OpenAI for conversational AI.
- Predict deal success using machine learning.
- Add interactive Plotly charts.
- Add authentication and role-based access.
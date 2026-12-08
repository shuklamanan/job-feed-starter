What broke: I have forgot to add the cors configuration, so mainly got connection error at CORS. Also, I thought there would be '|' operator (Union operator) exist in python, but the version I used, not conatins that;
What I changed: 
1. I have added the cors configuration.
2. also came from spring background so also tried to manage the routers-services pattern here as well. For Union; I used Optional keyword. 
3. Fixed APIRouter initialization by passing prefix as a keyword argument
What I threw away: Nothing specific that I threw apart. But, I avoid unnecessary complexity.

### react working
api/ → backend communication
components/ → reusable UI units
pages/ → screen-level orchestration
styles/ → centralized styling

### problem faced for generating data through LLM

External LLM replaced with deterministic generator due to API quota limits.
Architecture remains LLM-ready.

### for ruunning frontend 
Just download requirements.txt after entering into wiki-quiz-frontend
write in bash npm start

### for backend 
You have to be in your virtual env
write python -m venv venv(specify any name can be venv or anything)
source venv/activate/bin
then run ur requirements.txt of backend which is app folder
run fastapi dev main.py
you will see swagger ui interface which is for developer document 

## Tech Stack
FastAPI
PostgreSQL
SQLAlchemy
React.js


### for testing url you can paste any of this 

- https://en.wikipedia.org/wiki/Alan_Turing
- https://en.wikipedia.org/wiki/Artificial_intelligence
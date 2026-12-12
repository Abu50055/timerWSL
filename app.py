import time
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
import redis

app = FastAPI()
db = redis.Redis(host='timer_redis', port=6379, decode_responses=True)

@app.get("/", response_class=HTMLResponse)
def index():
    now = int(time.time())
    end_time = db.get("end_time")
    left = max(0, int(end_time) - now) if end_time else 0
    
    return f"""
    <html>
        <body style="font-family: sans-serif; padding: 30px;">
            <h2>Таймер обратного отсчёта</h2>
            <p style="font-size: 2em;">Осталось: <b id="t">{left}</b> сек.</p>
            <form action="/start" method="get">
                <input type="number" name="sec" value="45" min="1" max="3600" style="padding: 6px; width: 80px;">
                <button type="submit" style="padding: 6px 14px;">Старт</button>
            </form>
            <script>
                let s = {left};
                setInterval(() => {{ if (s > 0) {{ s--; document.getElementById('t').innerText = s; }} }}, 1000);
            </script>
        </body>
    </html>
    """

@app.get("/start")
def start(sec: int = 30):
    db.set("end_time", int(time.time()) + sec)
    return RedirectResponse(url="/", status_code=303)

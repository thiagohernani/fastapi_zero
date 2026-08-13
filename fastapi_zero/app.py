from http import HTTPStatus
from fastapi_zero.schemas import Message
from fastapi.responses import HTMLResponse

from fastapi import FastAPI

app = FastAPI(title='API Zero', version='0.1.0', description='API de exemplo para estudo do FastAPI')


@app.get(
        '/', 
        status_code=HTTPStatus.OK,
        response_model=Message
)
def read_root():
    return {'message': 'Hello World'}


@app.get('/html', response_class=HTMLResponse)
def health():
    return """
        <html>
            <head>
                <title>API Zero</title>
            </head>
            <body>
                <h1>API Zero</h1>
                <p>API de exemplo para estudo do FastAPI</p>
            </body>
        </html>"""
# PBC_SDD
MSFT - Spec Driven Development

## Run the math API

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Send a calculation request to `http://127.0.0.1:8000/calculate`:

```bash
curl -X POST http://127.0.0.1:8000/calculate ^
  -H "Content-Type: application/json" ^
  -d "{\"a\": 10, \"b\": 2, \"operation\": \"divide\"}"
```

The interactive API documentation is available at `http://127.0.0.1:8000/docs`.

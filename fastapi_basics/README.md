# FastAPI Basics — Pressure Unit Converter API

An introductory FastAPI service (`main.py`) that wraps the pressure converter from `tool_1_unit_converter` into a REST endpoint with Pydantic request validation and error handling.

## Supported Units
`pa`, `kpa`, `bar`, `psi`

## Run Locally

```bash
cd fastapi_basics
pip install fastapi uvicorn
uvicorn main:app --reload
```

Open interactive API docs at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Endpoint

### `POST /convert`

**Request Body:**
```json
{
  "value": 5,
  "from_unit": "bar",
  "to_unit": "psi"
}
```

**Response (`200 OK`):**
```json
{
  "input": "5.0 bar",
  "output": "72.51887 psi",
  "result": 72.51887
}
```

Passing an unsupported unit returns `400 Bad Request` with the list of valid units.

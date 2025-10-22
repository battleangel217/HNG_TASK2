# API Documentation

This document describes the API endpoints provided by the HNG_TASK2 project.

Base URL (local): http://127.0.0.1:8000
Base URL (deployed): https://hngtask2-production-9bf5.up.railway.app/

All endpoints are mounted under `/strings` (see `HNG2/urls.py`).

---

## Endpoints

1) GET /strings/
- Description: List stored strings and filter by properties.
- Query parameters (all optional):
  - `is_palindrome` (boolean) - filter for palindromic strings (true/false)
  - `min_length` (int) - minimum string length
  - `max_length` (int) - maximum string length
  - `word_count` (int) - number of words
  - `contains_character` (str) - substring to match (case-insensitive)
- Response: 200 OK
  - JSON shape: { data: [ { id, value, properties, created_at } ], count: int, filters_applied: {...} }

Example:
```
GET /strings/?is_palindrome=true&min_length=3
```

---

2) POST /strings/
- Description: Create a new string resource. The API computes properties (length, sha256 hash, palindrome, word_count, character frequency map).
- Body (JSON): { "value": "your string here" }
- Responses:
  - 201 Created: returns created resource
  - 400 Bad Request: missing `value` or validation error
  - 409 Conflict: string already exists
  - 422 Unprocessable Entity: non-string or contains digits

Example request:
```
POST /strings/
Content-Type: application/json

{ "value": "level" }
```

---

3) GET /strings/<string_value>
- Description: Retrieve a single stored string by its exact value.
- Path param: `string_value` - the stored string (URL-encoded as needed)
- Responses:
  - 200 OK: string object
  - 404 Not Found: not present

Example:
```
GET /strings/level
```

---

4) DELETE /strings/<string_value>
- Description: Delete stored string by value
- Responses:
  - 204 No Content: deleted
  - 404 Not Found: not present

---

5) GET /strings/filter-by-natural-language?query=<text>
- Description: Accepts a small set of supported natural-language queries and maps them to filters.
- Supported queries (exact matches, case-insensitive):
  - "all single word palindromic strings"
  - "strings longer than 10 characters"
  - "palindromic strings that contain the first vowel"
  - "strings containing the letter z"
- Responses:
  - 200 OK: returns matching strings
  - 400 Bad Request: unsupported natural-language query
  - 422 Unprocessable Entity: parsed filters returned no results

Example:
```
GET /strings/filter-by-natural-language?query=all%20single%20word%20palindromic%20strings
```

---

## Data shapes

Value resource:
- id: string (sha256 digest computed from the value)
- value: string (the stored string)
- properties: object containing:
  - length: number
  - is_palindrome: boolean
  - unique_characters: number
  - word_count: number
  - sha256_hash: string
  - character_frequency_map: object (char -> count)
- created_at: datetime

---

## Developer notes & TODOs

- `app1/urls.py` currently declares paths with leading slashes and a non-standard pattern for path parameters. Recommended changes:
  - Replace `path('/{<str:string_value>}', GetValueViews.as_view(), name="get_value")` with `path('<str:string_value>/', GetValueViews.as_view(), name='get_value')`.
  - Replace `path('/filter-by-natural-language', ...)` with `path('filter-by-natural-language/', ...)`.

- `NaturalLanguageView` supports only a handful of exact-match queries. If you need more robust NL parsing, consider integrating a simple parser or using a keyword-based approach.

- When sending `string_value` in the URL, ensure it is URL-encoded. Example: spaces -> `%20`.

- Consider adding pagination to the list endpoint when the dataset grows.

---

If you want, I can open a pull request with the `app1/urls.py` fixes and add example curl commands to this doc.

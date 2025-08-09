# shrt62

`shrt62` is a lightweight Python utility for generating short, unique IDs using hashing and Base62 encoding.
Perfect for use cases like URL shorteners, link tracking, database keys, or anywhere you need compact and unique identifiers.

---

## **Features**

* 🔑 Generates short, unique Base62-encoded IDs
* ⚡ Fast and lightweight, no heavy dependencies
* 🛠 Simple API with minimal setup
* 🌐 IDs are URL-friendly and safe to use in links

---

## **Installation**

```bash
pip install shrt62
```

---

## **Usage**

```python
from shrt62 import Generator

hashing_util = Generator()

for i in range(5):
    unique_id = hashing_util.generate()
    print(f"Generated unique ID: {unique_id}")
```

**Example Output:**

```
Generated unique ID: z8V2j3Q
Generated unique ID: Pq9mLk1
Generated unique ID: Xh2T5aW
Generated unique ID: 1jZmQe7
Generated unique ID: Lp3nHq9
```

---

## **API**

### `Generator()`

Creates a new ID generator instance.

### `.generate()`

Generates a unique Base62-encoded ID.
Returns:

```python
str  # A short, unique, URL-safe ID
```

---

## **License**

This project is licensed under the MIT License.

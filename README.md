# Products API

Каталог продуктов на FastAPI.

## Запуск

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Документация: http://localhost:8000/docs

## Эндпоинты

| Метод  | URL                | Описание               |
|--------|--------------------|------------------------|
| POST   | /products          | Создать продукт        |
| GET    | /products          | Список (с фильтрами)  |
| GET    | /products/{id}     | Получить по id         |
| PUT    | /products/{id}     | Заменить продукт       |
| DELETE | /products/{id}     | Удалить продукт        |

## Фильтры GET /products

- `min_price` — минимальная цена
- `max_price` — максимальная цена
- `in_stock` — наличие (true/false)

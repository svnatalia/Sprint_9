FROM python:3.13-slim

WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем проект
COPY . .

# Команда по умолчанию для запуска тестов в контейнере
CMD ["pytest", "--alluredir=allure-results"]
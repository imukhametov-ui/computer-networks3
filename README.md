# Computer Networks — Homework 3

## Веб-протоколи та прикладний рівень

Домашнє завдання №3 з дисципліни «Основи комп'ютерних мереж».

### Мета роботи

Практичне дослідження веб-протоколів, HTTP-методів, TLS-сертифікатів, механізмів безпеки Cookies та архітектури мережевих застосунків.

### Виконані завдання

- [x] Аналіз HTTP-заголовків та статус-кодів.
- [x] Дослідження методів GET та POST.
- [x] Перевірка TLS-сертифіката.
- [x] Аналіз безпеки Cookies.
- [x] Архітектурне моделювання онлайн-біржі.

### Використані технології та інструменти

- Ubuntu 22.04 LTS
- Oracle VirtualBox
- Python 3.10.12
- curl
- OpenSSL
- HTTP/1.0, HTTP/1.1, HTTP/2
- TLS 1.3
- WebSocket
- gRPC
- Mermaid
- Git та GitHub

### Структура репозиторію

```text
computer-networks3/
├── homework/
│   └── module2/
│       └── mukhametov_homework_3.md
├── server.py
└── README.md
```

### Запуск локального REST API

```bash
git clone https://github.com/imukhametov-ui/computer-networks3.git
cd computer-networks3
python3 server.py
```

Адреса сервера: `http://127.0.0.1:8080`

Доступні endpoints:

| Метод | Endpoint | Призначення |
|---|---|---|
| GET | /posts | Отримання списку ресурсів |
| POST | /posts | Створення нового ресурсу |

Додаткові бібліотеки не потрібні. Дані зберігаються в оперативній пам'яті до завершення роботи сервера.

### Звіт

[Домашнє завдання №3 — повний звіт](homework/module2/mukhametov_homework_3.md)

### Автор

Ігор Мухаметов

2026 рік.

from .schemas import ChatMessage, ChatResponse


FAQ_RU: dict[str, tuple[str, str]] = {
    "стоимость": (
        "pricing",
        "Мы работаем по подписке. Напишите ваш ИНН и страну, пришлем точный расчёт.",
    ),
    "цены": (
        "pricing",
        "Тариф зависит от объёма документов и юрисдикции. Ответим оперативно по email.",
    ),
    "интеграции": (
        "integrations",
        "Crystal.tax интегрируется с 1С, МойСклад и Excel-выгрузками.",
    ),
    "поддержка": (
        "support",
        "Поддержка по email и Telegram, время реакции — до 1 рабочего часа.",
    ),
    "демо": (
        "demo",
        "Готовы показать демо 15 минут. Оставьте email и удобное время.",
    ),
}


def respond(message: ChatMessage) -> ChatResponse:
    text = message.text.lower()
    for keyword, (intent, reply) in FAQ_RU.items():
        if keyword in text:
            return ChatResponse(reply=reply, intent=intent)
    return ChatResponse(
        reply=(
            "Спасибо за обращение! Кратко опишите задачи по налогам и оставьте email — "
            "мы ответим и предложим следующий шаг."
        ),
        intent="fallback",
    )

from states.constants import BANKS, CATEGORIES, OPERATION_EXPENSE, OPERATION_INCOME, OPERATION_TRANSFER, STATUSES, TRANSFER_CARD_TO_CASH, TRANSFER_CASH_TO_CARD


def button(text, callback_data):
    return {"text": text, "callback_data": callback_data}


def inline_keyboard(rows):
    return {"inline_keyboard": rows}



def main_reply_keyboard(include_balance=False):
    rows = [
        [{"text": "➕ Добавить операцию"}, {"text": "📊 Отчет"}],
        [{"text": "📜 История"}, {"text": "🗑️ Удалить"}],
        [{"text": "✏️ Изменить"}, {"text": "🔁 Статус"}],
    ]
    if include_balance:
        rows.append([{"text": "💰 Остатки"}, {"text": "📄 Таблица"}])
    rows.append([{"text": "ℹ️ Помощь"}])
    return {
        "keyboard": rows,
        "resize_keyboard": True,
        "is_persistent": True,
        "one_time_keyboard": False,
        "input_field_placeholder": "Выберите действие",
    }


def main_menu_keyboard(include_balance=False):
    rows = [
        [button("➕ Добавить операцию", "cmd:add"), button("📊 Отчет", "cmd:report")],
        [button("📜 История", "cmd:history"), button("🗑️ Удалить", "cmd:delete")],
        [button("✏️ Изменить", "cmd:edit"), button("🔁 Статус", "cmd:status")],
    ]
    if include_balance:
        rows.append([button("💰 Остатки", "cmd:balance"), button("📄 Таблица", "cmd:sheet")])
    rows.append([button("ℹ Помощь", "cmd:help")])
    return inline_keyboard(rows)


def operation_type_keyboard(include_admin_operations=False):
    rows = []
    if include_admin_operations:
        rows.append([button(f"📈 {OPERATION_INCOME}", "operation:income")])
    rows.append([button(f"📉 {OPERATION_EXPENSE}", "operation:expense")])
    if include_admin_operations:
        rows.append([button(f"🔁 {OPERATION_TRANSFER}", "operation:transfer")])
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def transfer_direction_keyboard():
    return inline_keyboard(
        [
            [button(f"💵➡️🏦 {TRANSFER_CASH_TO_CARD}", "transfer:cash_to_card")],
            [button(f"🏦➡️💵 {TRANSFER_CARD_TO_CASH}", "transfer:card_to_cash")],
            [button("❌ Отмена", "flow:cancel")],
        ]
    )


def payment_keyboard():
    return inline_keyboard(
        [
            [button("💵 Наличные", "payment:cash")],
            [button("🏦 Карта", "payment:card")],
            [button("❌ Отмена", "flow:cancel")],
        ]
    )


def bank_keyboard():
    emoji = {
        "Сбербанк": "🟢",
        "ВТБ": "🔵",
        "Газпромбанк": "🧭",
        "Альфа-Банк": "🔴",
        "Промсвязьбанк": "🟠",
        "Совкомбанк": "🟣",
        "Т-Банк": "🟡",
        "Другой банк": "✏️",
    }
    rows = [[button(f"{emoji.get(bank, '🏦')} {bank}", f"bank:{bank}")] for bank in BANKS]
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def category_keyboard():
    emoji = {
        "Подписки": "💳",
        "Зарплата": "💰",
        "Офис": "🏢",
        "М": "Ⓜ️",
        "Агенты": "🤝",
        "HR": "👥",
        "Обучение": "🎓",
        "Маркетинг": "📢",
        "Прочее": "📁",
    }
    rows = [[button(f"{emoji.get(category, '')} {category}".strip(), f"category:{category}")] for category in CATEGORIES]
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def status_keyboard(prefix="status"):
    emoji = {
        "Оплачен": "✅",
        "На рассмотрении": "⏳",
        "Отказ": "❌",
    }
    rows = [[button(f"{emoji.get(status, '')} {status}".strip(), f"{prefix}:{status}")] for status in STATUSES]
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def status_records_keyboard(items):
    rows = []
    for index, item in enumerate(items, start=1):
        record = item["record"]
        date_time = record.get("Дата и время", "")
        amount = record.get("Сумма", "")
        description = record.get("Описание", "")
        status = record.get("Статус", "") or "без статуса"
        owner = record.get("Chat ID", "")
        label = f"{index}. {date_time} | {amount} ₽ | {description} | {status} | {owner}"
        if len(label) > 60:
            label = label[:57] + "..."
        rows.append([button(label, f"status_row:{item['row_number']}")])
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def edit_records_keyboard(items):
    rows = []
    for index, item in enumerate(items, start=1):
        record = item["record"]
        label = (
            f"{index}. {record.get('Дата и время', '')} | "
            f"{record.get('Тип операции', '')} | {record.get('Сумма', '')} ₽ | "
            f"{record.get('Описание', '')}"
        )
        if len(label) > 60:
            label = label[:57] + "..."
        rows.append([button(label, f"edit_row:{item['row_number']}")])
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def edit_fields_keyboard(record):
    rows = [
        [button("💰 Сумма", "edit_field:amount"), button("📝 Описание", "edit_field:description")],
    ]
    if record.get("Тип операции") == OPERATION_TRANSFER:
        rows.append([button("🔁 Направление", "edit_field:direction")])
    else:
        rows.append([button("🏷️ Категория", "edit_field:category"), button("💳 Источник", "edit_field:payment")])
    if record.get("Тип оплаты") == "Карта" or record.get("Банк") or record.get("Карта или телефон"):
        rows.append([button("🏦 Банк", "edit_field:bank"), button("📱 Карта/телефон", "edit_field:card_phone")])
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def edit_category_keyboard():
    emoji = {
        "Подписки": "💳", "Зарплата": "💰", "Офис": "🏢", "М": "Ⓜ️",
        "Агенты": "🤝", "HR": "👥", "Обучение": "🎓",
        "Маркетинг": "📢", "Прочее": "📁",
    }
    rows = [[button(f"{emoji.get(value, '')} {value}".strip(), f"edit_value:category:{value}")] for value in CATEGORIES]
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def edit_payment_keyboard():
    return inline_keyboard(
        [
            [button("💵 Наличные", "edit_value:payment:Наличные")],
            [button("🏦 Карта", "edit_value:payment:Карта")],
            [button("❌ Отмена", "flow:cancel")],
        ]
    )


def edit_bank_keyboard():
    emoji = {
        "Сбербанк": "🟢", "ВТБ": "🔵", "Газпромбанк": "🧭",
        "Альфа-Банк": "🔴", "Промсвязьбанк": "🟠", "Совкомбанк": "🟣",
        "Т-Банк": "🟡", "Другой банк": "✏️",
    }
    rows = [[button(f"{emoji.get(value, '🏦')} {value}", f"edit_value:bank:{value}")] for value in BANKS]
    rows.append([button("❌ Отмена", "flow:cancel")])
    return inline_keyboard(rows)


def edit_direction_keyboard():
    return inline_keyboard(
        [
            [button(f"💵➡️🏦 {TRANSFER_CASH_TO_CARD}", "edit_value:direction:cash_to_card")],
            [button(f"🏦➡️💵 {TRANSFER_CARD_TO_CASH}", "edit_value:direction:card_to_cash")],
            [button("❌ Отмена", "flow:cancel")],
        ]
    )


def confirm_keyboard():
    return inline_keyboard(
        [
            [button("✅ Сохранить", "confirm:save")],
            [button("❌ Отмена", "confirm:cancel")],
        ]
    )


def saved_keyboard():
    return inline_keyboard(
        [
            [button("↩️ Отменить запись", "undo:saved")],
            [button("➕ Добавить еще", "cmd:add")],
        ]
    )



def gto_detail_keyboard(start_dt, end_dt):
    start_timestamp = int(start_dt.timestamp())
    end_timestamp = int(end_dt.timestamp())
    return inline_keyboard(
        [
            [
                button(
                    "🏅 Детализация ГТО",
                    f"gto_detail:{start_timestamp}:{end_timestamp}",
                )
            ]
        ]
    )


def report_keyboard():
    return inline_keyboard(
        [
            [button("Сегодня", "report:today"), button("7 дней", "report:week")],
            [button("Месяц", "report:month")],
            [button("📅 Произвольный период", "report:custom")],
        ]
    )



def delete_records_keyboard(items):
    rows = []
    for index, item in enumerate(items, start=1):
        record = item["record"]
        label = (
            f"{index}. {record.get('Дата и время', '')} | "
            f"{record.get('Сумма', '')} ₽ | {record.get('Описание', '')}"
        )
        if len(label) > 60:
            label = label[:57] + "..."
        rows.append([button(label, f"delete_row:{item['row_number']}")])
    rows.append([button("❌ Отмена", "delete:cancel")])
    return inline_keyboard(rows)


def delete_request_keyboard():
    return inline_keyboard(
        [
            [button("📨 Отправить администратору", "delete:request")],
            [button("❌ Отмена", "delete:cancel")],
        ]
    )


def delete_approval_keyboard(owner_chat_id):
    return inline_keyboard(
        [
            [button("✅ Разрешить удаление", f"delete_approval:approve:{owner_chat_id}")],
            [button("❌ Отклонить", f"delete_approval:reject:{owner_chat_id}")],
        ]
    )


def delete_confirm_keyboard():
    return inline_keyboard(
        [
            [button("✅ Удалить", "delete:confirm")],
            [button("❌ Отмена", "delete:cancel")],
        ]
    )

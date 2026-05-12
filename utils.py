def prompt_int(prompt: str) -> int | None:
    """Запрашивает целое число у пользователя. Возвращает None при ошибке."""
    try:
        return int(input(prompt))
    except ValueError:
        print("Ошибка: введите корректный числовой ID.")
        return None


def confirm(message: str) -> bool:
    """Запрашивает подтверждение действия (y/n)."""
    answer = input(f"{message} (y/n): ").strip().lower()
    return answer == "y"

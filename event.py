import random


def get_event(place: str) -> str:
  """Генерує подію або випробування, залежно від локації (place).

  Повертає рядок з описом події.
  """
  events = [
      f"У місці '{place}' раптово згасло світло і зачинилися двері",
      f"Посеред локації '{place}' з'явився старий робот із загадкою",
      f"На шляху в '{place}' виникла лазерна пастка",
  ]

  # TODO: Придумай 3-4 власні події або умову if/elif під різні локації
  chosen_event = random.choice(events)

  return chosen_event


# Перевірка роботи файлу окремо: запускай `python event.py`
if __name__ == "__main__":
  print("Тест event.py:", get_event("Тестова локація"))
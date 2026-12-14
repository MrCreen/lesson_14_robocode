import random


def get_world() -> str:
  """Обирає локацію (випадково зі списку або через вибір гравця).

  Повертає рядок з назвою місця.
  """
  locations = [
      "Закинута космічна станція",
      "Неонове підземелля",
      "Крижана вежа",
  ]

  # TODO: Додай свої локації та зроби вибір (через random.choice або input)
  chosen_place = random.choice(locations)

  return chosen_place


# Перевірка роботи файлу окремо: запускай `python world.py`
if __name__ == "__main__":
  print("Тест world.py:", get_world())
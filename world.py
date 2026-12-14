import random


def get_world() -> str:
  """Обирає локацію (випадково зі списку або через вибір гравця).

  Повертає рядок з назвою місця.
  """
  locations = [
      "Закинута космічна станція",
      "Неонове підземелля",
      "Крижана вежа",
      "Підводна лабораторія",
      "Забутий храм у джунглях",
      "Літаючий острів",
      "Звалище роботів",
  ]

  print("\nОберіть локацію (або натисніть enter для рандому): ")
  for i, location in enumerate(locations, 1):
      print(f"{i}. {location }")

  choice = input("Ваш вибір: ").strip()

  if choice.isdigit() and 1 <= int(choice) <= len(locations):
    chosen_place = locations[int(choice) - 1]
  else:
      chosen_place = random.choice(locations)

  return chosen_place

# Перевірка роботи файлу окремо: запускай `python world.py`
if __name__ == "__main__":
  print("Тест world.py:", get_world())
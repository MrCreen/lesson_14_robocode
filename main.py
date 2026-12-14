from ending import get_ending
from event import get_event
from hero import get_hero
from world import get_world


def main():
  print("=== ГЕНЕРАТОР ПРИГОД ===\n")

  hero_name, hero_role = get_hero()
  place = get_world()
  challenge = get_event(place)
  result = get_ending(hero_role, challenge)

  print("\n" + "=" * 25)
  print("       ВАША ІСТОРІЯ")
  print("=" * 25)
  print(f"Герой:   {hero_name} ({hero_role})")
  print(f"Локація: {place}")
  print(f"Подія:   {challenge}")
  print(f"Фінал:   {result}")
  print("=" * 25)


if __name__ == "__main__":
  main()
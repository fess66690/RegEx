from os.path import split
from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re
with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

# TODO 1: выполните пункты 1-3 ДЗ
# 1. Приводим фио к формату БД.
for x in contacts_list:
  fio = ' '.join(x[:3]).split()
  z = 0
  for y in fio:
    x[z] = fio[z]
    z +=1


# 2. Приводим телефонные номера к нужному формату.
phone_pattern = r'(\+7|7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(?:доб\.|доб|д.)\s*(\d+)\)?)?'
phone_sub = r'+7(\2)\3-\4-\5'
phone_sub_ext = r'+7(\2)\3-\4-\5 доб.\6'

for contact in contacts_list[1:]:
    if contact[5]:  # если есть поле с телефоном
        match = re.search(phone_pattern, contact[5])
        if match:
            if match.group(6):  # если есть добавочный номер
                contact[5] = re.sub(phone_pattern, phone_sub_ext, contact[5])
            else:
                contact[5] = re.sub(phone_pattern, phone_sub, contact[5])

#3. Объеденяем все дублирующиеся записи о человеке в одну.
contacts_dict = {}

for contact in contacts_list[1:]:
  key = (contact[0], contact[1])  # группируем по фамилии и имени

  if key not in contacts_dict:
    contacts_dict[key] = contact.copy()
  else:
    # объединяем с существующей записью
    existing = contacts_dict[key]
    for i in range(len(contact)):
      if contact[i] and not existing[i]:
        existing[i] = contact[i]
    contacts_dict[key] = existing

# Формируем итоговый список с заголовком
result_list = [contacts_list[0]]  # добавляем заголовок
result_list.extend(contacts_dict.values())


# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(result_list)